---
title: "Build an LLM Wiki From First Principles"
type: article
year: 2026
category: applications
raw_path: raw/articles/iusztin-2026-build-an-llm-wiki-from.md
raw_filename: "iusztin-2026-build-an-llm-wiki-from.md"
source_collection: external
author: "Paul Iusztin"
publisher: "Decoding AI Magazine"
publication_date: "2026-10-20"
url: "https://www.decodingai.com/p/build-llm-wiki-first-principles"
tags: [llm-wiki, knowledge-graph, markdown, obsidian, rag, progressive-disclosure]
figures:
  - id: fig01
    label: "Image 1"
    kind: figure
    file: assets/iusztin-2026-build-an-llm-wiki-from/fig01.png
    raw: raw/articles/iusztin-2026-build-an-llm-wiki-from-figures/fig01.png
    caption: "출처 14개에서 노드 17개를 만든 실습 위키의 연결 구조"
    strategy: fetched
    curated: true
  - id: fig02
    label: "Image 2"
    kind: figure
    file: assets/iusztin-2026-build-an-llm-wiki-from/fig02.png
    raw: raw/articles/iusztin-2026-build-an-llm-wiki-from-figures/fig02.png
    caption: "출처 135개와 노드 120개가 모인 집필 위키의 초기 구조"
    strategy: fetched
    curated: true
  - id: fig03
    label: "Image 3"
    kind: figure
    file: assets/iusztin-2026-build-an-llm-wiki-from/fig03.png
    raw: raw/articles/iusztin-2026-build-an-llm-wiki-from-figures/fig03.png
    caption: "자료를 원본으로 보관하고 가공한 위키에서 질문에 답하는 경로"
    strategy: fetched
    curated: true
  - id: fig04
    label: "Image 4"
    kind: figure
    file: assets/iusztin-2026-build-an-llm-wiki-from/fig04.png
    raw: raw/articles/iusztin-2026-build-an-llm-wiki-from-figures/fig04.png
    caption: "두 출처가 에이전트 메모리를 함께 다룰 때 개념 페이지가 생기는 과정"
    strategy: fetched
    curated: true
  - id: fig05
    label: "Image 5"
    kind: figure
    file: assets/iusztin-2026-build-an-llm-wiki-from/fig05.png
    raw: raw/articles/iusztin-2026-build-an-llm-wiki-from-figures/fig05.png
    caption: "세 폴더의 인덱스에서 루트 인덱스를 만들고 개요와 로그를 갱신하는 순서"
    strategy: fetched
    curated: true
  - id: fig06
    label: "Image 6"
    kind: figure
    file: assets/iusztin-2026-build-an-llm-wiki-from/fig06.png
    raw: raw/articles/iusztin-2026-build-an-llm-wiki-from-figures/fig06.png
    caption: "루트 인덱스에서 각 분류 인덱스로 이어지는 직접 링크"
    strategy: fetched
    curated: true
  - id: fig07
    label: "Image 7"
    kind: figure
    file: assets/iusztin-2026-build-an-llm-wiki-from/fig07.png
    raw: raw/articles/iusztin-2026-build-an-llm-wiki-from-figures/fig07.png
    caption: "개념 인덱스에서 개별 개념 페이지로 이어지는 직접 링크"
    strategy: fetched
    curated: true
  - id: fig08
    label: "Image 8"
    kind: figure
    file: assets/iusztin-2026-build-an-llm-wiki-from/fig08.png
    raw: raw/articles/iusztin-2026-build-an-llm-wiki-from-figures/fig08.png
    caption: "인덱스에서 종합 페이지로 좁혀 가다가 필요할 때 원본까지 내려가는 탐색 순서"
    strategy: fetched
    curated: true
  - id: fig09
    label: "Image 9"
    kind: figure
    file: assets/iusztin-2026-build-an-llm-wiki-from/fig09.png
    raw: raw/articles/iusztin-2026-build-an-llm-wiki-from-figures/fig09.png
    caption: "다섯 종류의 입력을 원본과 공통 수집 기록으로 변환하는 어댑터"
    strategy: fetched
    curated: true
  - id: fig10
    label: "Image 10"
    kind: figure
    file: assets/iusztin-2026-build-an-llm-wiki-from/fig10.png
    raw: raw/articles/iusztin-2026-build-an-llm-wiki-from-figures/fig10.png
    caption: "각 출처의 요약을 병렬로 작성하고 모두 모인 뒤 여러 출처를 종합하는 순서"
    strategy: fetched
    curated: true
  - id: fig11
    label: "Image 11"
    kind: figure
    file: assets/iusztin-2026-build-an-llm-wiki-from/fig11.png
    raw: raw/articles/iusztin-2026-build-an-llm-wiki-from-figures/fig11.png
    caption: "질문 기록과 종합 노트, 미해결 질문을 기존 위키에 배치한 구조"
    strategy: fetched
    curated: true
  - id: fig12
    label: "Image 12"
    kind: figure
    file: assets/iusztin-2026-build-an-llm-wiki-from/fig12.png
    raw: raw/articles/iusztin-2026-build-an-llm-wiki-from-figures/fig12.png
    caption: "질문 한 건이 답변, 종합 노트, 미해결 질문, 저장소 노트로 이어지는 조건"
    strategy: fetched
    curated: true
  - id: fig13
    label: "Cover"
    kind: figure
    file: assets/iusztin-2026-build-an-llm-wiki-from/fig13.png
    raw: raw/articles/iusztin-2026-build-an-llm-wiki-from-figures/fig13.png
    caption: "서랍장에 문서를 정리하는 모습을 그린 기사 표지"
    strategy: fetched
    curated: false
  - id: fig14
    label: "Sponsor"
    kind: figure
    file: assets/iusztin-2026-build-an-llm-wiki-from/fig14.png
    raw: raw/articles/iusztin-2026-build-an-llm-wiki-from-figures/fig14.png
    caption: "후원사 Inngest의 서비스 소개 이미지"
    strategy: fetched
    curated: false
  - id: fig15
    label: "Page capture"
    kind: figure
    file: assets/iusztin-2026-build-an-llm-wiki-from/page-full.png
    raw: raw/articles/iusztin-2026-build-an-llm-wiki-from-figures/page-full.png
    caption: "제목과 도입부를 포함한 기사 상단 6000픽셀 캡처"
    strategy: screenshot
    curated: false
---

## 한 줄 요약 (One-line Summary)

Paul Iusztin은 원본을 한 번 읽어 출처별 요약을 만들고, 여러 출처에 등장한 주제를 Markdown 페이지로 묶어 다음 질문에 재사용하는 LLM 위키를 세 번의 실습으로 설명한다.

## 1. 자료 정보 (Document Information)

2026년 10월 20일 Decoding AI Magazine에 실린 구현 해설이다. 저자는 코딩 에이전트의 실행 환경을 조사하면서 대형 저장소 7개를 한꺼번에 비교하게 했을 때 피상적인 답을 얻었다. 저장소별로 미리 정리한 노트를 재사용하고 기사나 영상도 같은 방식으로 읽기 위해 프로젝트별 위키를 만들었다.

## 2. 주요 기여 (Key Contributions)

| 실습 | 추가한 기능 | 적용 예 |
|---|---|---|
| 로컬 위키 | 원본 복사, 출처 요약, 반복되는 주제 종합, 인덱스 조회 | 노트 5개에서 MCP와 CLI의 선택 기준 탐색 |
| 입력 확장 | 자료 형식별 수집과 공통 메타데이터, 병렬 작성 | 기사와 코드 저장소를 같은 주제 아래 연결 |
| 대화 기록 | 질문 포인터, 종합 노트, 미해결 질문 목록 | 구조 요약으로 답할 수 없는 저장소 질문에서 상세 노트 작성 |

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

원본에는 고유한 파일 식별자인 slug를 부여한다. 이미 수집한 slug는 건너뛰고 새 원본마다 출처 페이지 하나를 작성한다. 출처 페이지 앞부분의 YAML 영역인 frontmatter에 도구처럼 특정할 수 있는 대상과 여러 문서에 공통인 개념을 기록한다.

`count_mentions.py`는 서로 다른 출처 몇 개가 각 항목을 언급했는지 센다. 기본값인 2개에 이르면 해당 출처들을 종합해 독립 페이지를 쓴다. 새 자료와 연결된 페이지만 다시 작성하며, 원본 교체가 필요한 수정은 별도로 처리한다.

`build_index_md.py`는 제목과 설명을 읽어 폴더별 인덱스와 루트 인덱스를 재구성한다. 에이전트는 루트 인덱스, 관련 하위 인덱스 1~2개, 종합 페이지 1~3개 순서로 읽는다. 근거가 부족하면 출처 페이지와 원본을 열고, 답을 뒷받침한 페이지를 인용한다.

입력을 확장하면 어댑터가 URI 하나에서 원본 자료 하나와 출처 기록을 만든다. 자료별 수집과 출처 요약은 병렬로 진행한다. 종합 페이지를 쓰는 작업은 모든 출처 요약이 끝날 때까지 기다린다. 질문을 받으면 간단한 답은 대화에 남기고 여러 페이지를 종합한 답이나 사용자가 저장을 요청한 답은 노트로 남긴다. 미해결 질문은 별도 목록에 기록한다. 저장소 원본을 조사해 새로 쓴 노트는 수집 과정에 다시 들어간다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

| 사례 | 원문에서 보고한 결과 |
|---|---|
| 로컬 노트 | 노트 5개에서 출처 페이지 5개, 대상 4개, 개념 5개 |
| MCP와 CLI 선택 질문 | 연결 방식, CLI, MCP를 다룬 페이지 3개로 답변 |
| 다중 입력 실습 | 출처 14개, 노드 17개 |
| 책 집필 초기 화면 | 출처 135개, 노드 120개 |
| 총 12장 중 5장 집필 시점 | 원본 출처 196개, 저장소 7개, 노드 399개. 약 350쪽 초고의 장 사이 관계를 위한 위키도 별도 운영 |

저자는 수집에 Sonnet 5.5, 질의에 Opus 5.5를 사용했다고 기록했다. 수치는 사용 사례의 규모이며, 모델이나 검색 방식 사이의 성능 차이를 측정한 결과는 제시하지 않는다.

## 5. 한계와 향후 과제 (Limitations and Future Work)

- 파일을 차례로 여는 시간이 들고, 저자는 출처가 1,000개를 넘으면 수집과 검색의 확장이 어려워질 수 있다고 본다.
- 익숙한 주제에서 답을 대조했으나 관련 자료를 모두 찾았는지는 측정하지 않았다. 정식 검색 평가는 후속 과제다.
- 일회성 질의에는 선행 수집 비용이 크다. 코드 전체의 위키화는 커밋마다 동기화해야 하고, 모든 종합 답변을 저장하면 노트가 과도하게 늘어날 수 있다.

## 6. 관련 연구 (Related Work)

- [[applications/kmyu-2026-llm-wiki-pattern-synthesis|Karpathy의 LLM Wiki 패턴]]은 Markdown 위키에 지식을 계속 축적하는 접근을 정리한다. Iusztin은 프로젝트가 끝나면 위키도 폐기할 수 있게 범위를 좁힌다.
- [[applications/liu-2026-rag-llm-wiki-or-gbrain|RAG와 LLM Wiki의 선택 기준]]은 질문이 들어올 때 검색하는 방식과 미리 자료를 종합하는 방식의 용도를 비교한다.

## 7. 용어집 (Glossary)

| 용어 | 이 글에서의 뜻 |
|---|---|
| 출처 페이지 | 원본 하나의 요점, 주장, 인용과 연결 관계를 담은 문서 |
| 대상과 개념 | 출처에서 추출하는 두 분류. MCP 같은 대상과 에이전트 메모리 같은 아이디어를 구분한다. |
| 출처 수 기준 | 독립 페이지를 만들기 위해 같은 항목을 다뤄야 하는 서로 다른 출처의 최소 수 |
| progressive disclosure | 인덱스부터 읽고 답에 필요한 만큼만 상세 문서를 여는 방식 |
| 저장소 노트 | 구조 개요가 답하지 못한 질문을 실제 코드에서 확인하고 수집 과정에 다시 반영하는 문서 |

## 8. 그림 후보 (Figure Candidates)

| id | 원문 위치 | 설명 | 수집 방식 | 선택 |
|---|---|---|---|---|
| fig01 | 그림 1 | 출처 14개에서 노드 17개를 만든 실습 위키의 연결 구조 | fetched | 본문 수록 |
| fig02 | 그림 2 | 출처 135개와 노드 120개가 모인 집필 위키의 초기 구조 | fetched | 본문 수록 |
| fig03 | 그림 3 | 자료를 원본으로 보관하고 가공한 위키에서 질문에 답하는 경로 | fetched | 본문 수록 |
| fig04 | 그림 4 | 두 출처가 에이전트 메모리를 함께 다룰 때 개념 페이지가 생기는 과정 | fetched | 본문 수록 |
| fig05 | 그림 5 | 세 폴더의 인덱스에서 루트 인덱스를 만들고 개요와 로그를 갱신하는 순서 | fetched | 본문 수록 |
| fig06 | 그림 6 | 루트 인덱스에서 각 분류 인덱스로 이어지는 직접 링크 | fetched | 본문 수록 |
| fig07 | 그림 7 | 개념 인덱스에서 개별 개념 페이지로 이어지는 직접 링크 | fetched | 본문 수록 |
| fig08 | 그림 8 | 인덱스에서 종합 페이지로 좁혀 가다가 필요할 때 원본까지 내려가는 탐색 순서 | fetched | 본문 수록 |
| fig09 | 그림 9 | 다섯 종류의 입력을 원본과 공통 수집 기록으로 변환하는 어댑터 | fetched | 본문 수록 |
| fig10 | 그림 10 | 각 출처의 요약을 병렬로 작성하고 모두 모인 뒤 여러 출처를 종합하는 순서 | fetched | 본문 수록 |
| fig11 | 그림 11 | 질문 기록과 종합 노트, 미해결 질문을 기존 위키에 배치한 구조 | fetched | 본문 수록 |
| fig12 | 그림 12 | 질문 한 건이 답변, 종합 노트, 미해결 질문, 저장소 노트로 이어지는 조건 | fetched | 본문 수록 |
| fig13 | 표지 | 서랍장에 문서를 정리하는 모습을 그린 기사 표지 | fetched | 원본 보관 |
| fig14 | 후원사 | 후원사 Inngest의 서비스 소개 이미지 | fetched | 원본 보관 |
| fig15 | 페이지 상단 | 제목과 도입부를 포함한 기사 상단 6000픽셀 캡처 | screenshot | 원본 보관 |
