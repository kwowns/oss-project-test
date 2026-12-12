import argparse
from pathlib import Path
from ko_summarizer import LectureSummarizer


def parse_args():
    parser = argparse.ArgumentParser(
        description="Hugging Face KoBART 기반 한국어 강의록·기사 자동 요약기"
    )
    parser.add_argument(
        "--input",
        type=str,
        default="sample_data/lecture_note.txt",
        help="요약할 입력 텍스트 파일 경로 (.txt)",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="output/summary_result.md",
        help="요약 결과를 저장할 Markdown 파일 경로 (.md)",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    input_path = Path(args.input)

    if not input_path.exists():
        raise FileNotFoundError(f"입력 파일을 찾을 수 없습니다: {input_path}")

    raw_text = input_path.read_text(encoding="utf-8")
    summarizer = LectureSummarizer()
    result = summarizer.summarize_document(raw_text)
    saved_path = summarizer.save_markdown(
        result=result,
        output_path=args.output,
        source_title=f"자동 요약 리포트 ({input_path.name})",
    )

    print("\n" + "=" * 50)
    print(f"[완료] 원문 길이: {result['original_length']}자")
    print(f"[핵심 키워드] {', '.join(result['keywords'])}")
    print("[요약 결과]")
    for i, summary in enumerate(result["summaries"], start=1):
        print(f"  {i}. {summary}")
    print(f"[저장 위치] {saved_path}")
    print("=" * 50)


if __name__ == "__main__":
    main()
