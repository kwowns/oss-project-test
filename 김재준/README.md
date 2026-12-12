# 한국어 강의록·기사 자동 요약기 (Korean Lecture & Article Summarizer)

## 1. 프로젝트 개요
긴 한국어 강의 필기 노트나 뉴스 기사(`.txt`)를 입력받아 불필요한 공백과 특수문자를 정제한 뒤, Hugging Face의 사전학습 한국어 요약 모델(`digit82/kobart-summarization`)을 활용해 핵심 요약문과 주요 키워드를 추출하고 Markdown(`.md`) 리포트로 자동 저장하는 오픈소스 소프트웨어입니다.

### Custom 패키지 및 모듈 구성 (`ko_summarizer/`)
- `ko_summarizer/text_cleaner.py`: 정규표현식 기반 텍스트 정제(`clean_text`), 모델 최대 토큰 제한에 맞춘 문장 단위 분할(`split_chunks`), 불용어 필터링 기반 핵심 키워드 추출(`extract_keywords`)
- `ko_summarizer/summarizer.py`: KoBART 모델 추론(`LectureSummarizer`) 및 Markdown 요약 리포트 생성(`save_markdown`)

## 2. 실행 데모
![실행 데모 결과](./demo/demo_result.png)

## 3. 사용한 패키지 및 버전
- Python `3.15`
- `torch`: `2.15.0`
- `transformers`: `5.23.0`
- `tokenizers`: `0.23.3`

### 설치 방법
    pip install -r requirements.txt

## 4. 실행 방법
    # 기본 샘플 강의록 요약 실행
    python main.py

    # 원하는 텍스트 파일 지정 실행
    python main.py --input 경로/파일명.txt --output 경로/결과.md

## 5. 참고 자료
- Hugging Face Transformers 공식 문서: [https://huggingface.co/docs/transformers](https://huggingface.co/docs/transformers)
- KoBART Summarization 사전학습 모델 (`digit82/kobart-summarization`): [https://huggingface.co/digit82/kobart-summarization](https://huggingface.co/digit82/kobart-summarization)
