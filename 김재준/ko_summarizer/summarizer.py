from pathlib import Path
from datetime import datetime
import torch
from transformers import PreTrainedTokenizerFast, BartForConditionalGeneration
from .text_cleaner import clean_text, split_chunks, extract_keywords


class LectureSummarizer:
    """KoBART 사전학습 모델을 이용해 한국어 강의록 및 기사를 요약하는 클래스"""

    def __init__(self, model_name: str = "digit82/kobart-summarization"):
        self.model_name = model_name
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        print(f"[INFO] 모델 로딩 중: {self.model_name} (장치: {self.device})")
        self.tokenizer = PreTrainedTokenizerFast.from_pretrained(self.model_name)
        self.model = BartForConditionalGeneration.from_pretrained(self.model_name)
        self.model.to(self.device)
        self.model.eval()

    def summarize_chunk(self, text: str, max_length: int = 128, min_length: int = 24) -> str:
        """단일 텍스트 블록을 요약합니다."""
        inputs = self.tokenizer(
            text,
            return_tensors="pt",
            max_length=1024,
            truncation=True,
        )
        input_ids = inputs["input_ids"].to(self.device)

        with torch.no_grad():
            summary_ids = self.model.generate(
                input_ids=input_ids,
                max_length=max_length,
                min_length=min_length,
                num_beams=4,
                length_penalty=1.0,
                no_repeat_ngram_size=3,
                early_stopping=True,
            )

        return self.tokenizer.decode(summary_ids[0], skip_special_tokens=True).strip()

    def summarize_document(self, raw_text: str) -> dict:
        """전체 문서를 전처리, 분할 요약, 키워드 추출 후 결과 딕셔너리로 반환합니다."""
        cleaned = clean_text(raw_text)
        chunks = split_chunks(cleaned, max_chars=900)
        chunk_summaries = [self.summarize_chunk(chunk) for chunk in chunks]
        keywords = extract_keywords(cleaned, top_k=5)

        return {
            "original_length": len(cleaned),
            "chunk_count": len(chunks),
            "keywords": keywords,
            "summaries": chunk_summaries,
        }

    def save_markdown(self, result: dict, output_path: str, source_title: str = "강의록 요약") -> Path:
        """요약 결과를 Markdown 파일로 저장합니다."""
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        now = datetime.now().strftime("%Y-%m-%d %H:%M")
        keywords_str = ", ".join(f"`{kw}`" for kw in result["keywords"]) or "추출된 키워드 없음"
        summary_lines = "\n".join(
            f"{idx}. {line}" for idx, line in enumerate(result["summaries"], start=1)
        )

        md_content = (
            f"# {source_title}\n\n"
            f"- **생성 일시:** {now}\n"
            f"- **사용 모델:** `{self.model_name}`\n"
            f"- **원문 글자 수:** {result['original_length']}자 (총 {result['chunk_count']}개 구간 분할 처리)\n"
            f"- **핵심 키워드:** {keywords_str}\n\n"
            f"## 핵심 요약 결과\n\n"
            f"{summary_lines}\n"
        )

        path.write_text(md_content, encoding="utf-8")
        return path
