import re
from collections import Counter


def clean_text(raw_text: str) -> str:
    """불필요한 공백, 특수기호, 중복 줄바꿈을 정리합니다."""
    text = re.sub(r"\r\n?", "\n", raw_text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"[^\w\s가-힣ㄱ-ㅎㅏ-ㅣ.,?!:;()'\"%-]", " ", text)
    return text.strip()


def split_chunks(text: str, max_chars: int = 900) -> list[str]:
    """모델 입력 한계를 넘지 않도록 문장 단위로 텍스트를 분할합니다."""
    sentences = re.split(r"(?<=[.!?다요])\s+", text)
    chunks = []
    current_chunk = ""

    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue
        if len(current_chunk) + len(sentence) + 1 <= max_chars:
            current_chunk = f"{current_chunk} {sentence}".strip()
        else:
            if current_chunk:
                chunks.append(current_chunk)
            if len(sentence) > max_chars:
                for i in range(0, len(sentence), max_chars):
                    chunks.append(sentence[i : i + max_chars])
                current_chunk = ""
            else:
                current_chunk = sentence

    if current_chunk:
        chunks.append(current_chunk)

    return chunks


def extract_keywords(text: str, top_k: int = 5) -> list[str]:
    """텍스트에서 자주 등장하는 핵심 단어를 추출합니다."""
    stopwords = {
        "그리고", "하지만", "그러나", "따라서", "또한", "대한", "통해", "위해",
        "있는", "하는", "되는", "입니다", "합니다", "있다", "한다", "것이다",
        "수업", "내용", "경우", "때문", "가지", "부분", "등의", "이를"
    }
    words = re.findall(r"[가-힣]{2,}|[A-Za-z]{2,}", text)
    filtered = [w for w in words if w.lower() not in stopwords]
    counts = Counter(filtered)
    return [word for word, _ in counts.most_common(top_k)]
