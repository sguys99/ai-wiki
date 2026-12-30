---
title: "RAGFlow"
type: repo
year: 2026
category: database
raw_path: raw/repos/infiniflow-ragflow.md
raw_filename: "infiniflow-ragflow.md"
source_collection: external
org: "infiniflow"
repo: "ragflow"
url: "https://github.com/infiniflow/ragflow"
fetched_at: "2026-12-30"
readme_blob_sha: "5b629984668601b961b0a266be3fb9de9bed5661"
license: "Apache-2.0"
tags: [rag, agentic-rag, document-parsing, chunking, reranking, knowledge-compilation, mcp]
figures:
  - id: fig01
    label: "RAGFlow in the GitHub Octoverse"
    kind: figure
    raw: https://raw.githubusercontent.com/infiniflow/ragflow-docs/refs/heads/image/image/ragflow-octoverse.png
    caption: "GitHub Octoverse에 소개된 RAGFlow"
    strategy: manual
    curated: false
  - id: fig02
    label: "Chunking demonstration"
    kind: figure
    raw: https://raw.githubusercontent.com/infiniflow/ragflow-docs/refs/heads/image/image/chunking.gif
    caption: "문서의 chunking 결과를 확인하는 시연"
    strategy: manual
    curated: false
  - id: fig03
    label: "Agentic workflow demonstration"
    kind: figure
    raw: https://raw.githubusercontent.com/infiniflow/ragflow-docs/refs/heads/image/image/agentic-dark.gif
    caption: "에이전트 워크플로 시연"
    strategy: manual
    curated: false
  - id: fig04
    label: "RAGFlow system architecture"
    kind: figure
    raw: https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/structure.jpg
    caption: "RAGFlow 시스템 구성도"
    strategy: manual
    curated: false
---

## 한 줄 요약 (One-line Summary)

RAGFlow는 문서와 데이터셋을 위키나 연표로 정리하고, 복잡한 질문에는 여러 차례 검색해 근거를 확인한 뒤 출처와 함께 답하는 오픈소스 RAG 엔진이다.

## 1. 자료 정보 (Document Information)

| 항목 | 내용 |
|---|---|
| 출처 | [infiniflow/ragflow](https://github.com/infiniflow/ragflow)의 main 브랜치 영문 README, Apache-2.0 |
| 수집 기준 | 2026년 12월 30일 수집본이며 Docker 예시는 `v1.1.0` 태그를 사용한다. |
| 제공 방식 | [클라우드](https://cloud.ragflow.io)와 로컬 배포를 지원한다. 로컬에서는 Docker로 배포하거나 소스에서 직접 빌드한다. |

## 2. 주요 기여 (Key Contributions)

- 문서를 검색 단위인 chunk로 나누는 과정을 chunking이라 한다. 사용자는 템플릿을 선택하고 분할 결과를 화면에서 검토해 조정할 수 있다.
- Knowledge Compilation은 문서 한 건 또는 데이터셋의 내용을 재사용할 수 있는 구조로 정리하는 기능이다. 생성에 쓸 모델과 처리 규칙을 설정하고 결과를 조회하거나 갱신할 수 있다.
- Agentic Retrieval은 모델이 질문을 분석하고 필요하면 하위 질문으로 나눠 근거를 찾고 검증하는 기능이다. 검색과 추론(reasoning)의 깊이는 네 가지 모드로 조절한다.

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

### 문서 처리와 질문 처리

README의 Key Features에서 두 기능의 입력과 결과를 구분한다. 예를 들어 배포 안내서에서 버전별 연표를 생성하면 여러 질문에 활용할 자료가 남는다. 반면 특정 환경에서 필요한 설정을 묻는 질의(query)를 처리할 때는 해당 환경에 적용되는 조건을 찾아야 한다.

| 원문 위치 | 입력과 처리 | 결과 또는 확인 지점 |
|---|---|---|
| Compatibility with heterogeneous data sources | 사무 문서, PDF와 스캔본, 이미지, 웹 페이지, 구조화 데이터 등을 읽는다. | Template-based chunking에서 분할 방식을 선택한다. |
| Knowledge Compilation | 문서 또는 데이터셋에 템플릿을 적용한다. | 위키, 그래프, 트리, PageIndex, 마인드맵, 연표, 스킬 등 7종을 생성하거나 다시 만들 수 있다. |
| Agentic Retrieval | 질문의 복잡도에 따라 Low, Medium, High, Ultra 중 하나를 선택한다. | 모델이 필요에 따라 검색과 추론을 반복해 답변의 근거를 모은다. |
| Automated and effortless RAG workflow | 여러 경로에서 찾은 후보를 합쳐 reranking을 수행한다. reranking은 후보가 질문과 얼마나 관련 있는지 다시 평가해 순서를 정하는 과정이다. | Grounded citations 절에서는 사용자가 주요 참조 자료와 인용 출처를 확인할 수 있다고 설명한다. |

README는 모든 질문에서 일곱 가지 결과물을 미리 생성해야 한다는 조건을 두지 않는다. 또한 어떤 검색 모드에서 어떤 자료를 우선 참조하는지 명시하지 않는다.

### 배포와 연동

| 원문 위치 | 구성과 확인 방법 |
|---|---|
| Docker Deployment | 권장 시작 사양은 CPU 4코어, 메모리 16GB, 여유 디스크 50GB다. Docker 24.0.0 이상과 Compose v2.26.1 이상을 사용한다. |
| Start up the server | Elasticsearch를 쓰면 Docker 호스트의 `vm.max_map_count`를 262144 이상으로 설정한다. Infinity에서는 대체로 이 조치가 필요 없다. |
| Docker Configuration and Adjustment | `docker/.env`와 `docker/docker-compose.yml`로 배포를 구성한다. 수집본은 macOS를 미지원으로 명시한다. |
| Launch from Source | Go 1.27, Clang 20, LLD 20, CMake 4.0 이상과 PCRE2 개발 파일을 준비한다. 단일 Go 프로세스가 서비스를 실행하며 기본 포트는 Admin 9381, API 9380이다. |
| Agent Skills | `plugins/ragflow`는 배포와 MCP 검색, Python SDK 작업을 지원한다. MCP는 에이전트가 외부 도구에 접근하는 표준 프로토콜이다. |

기본 MySQL 설정에서는 이미지가 서비스를 시작하기 전에 데이터베이스 마이그레이션을 실행한다. 의존 서비스가 정상이고 RAGFlow 컨테이너가 실행 중이면 `/api/v1/system/healthz`에서 HTTP 200 응답을 확인한다. 로그인 후에는 모델별로 이름과 주소, API 키를 등록한다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

Latest Updates에는 2026년의 기능 추가와 릴리스가 실려 있다. 검색 정확도나 지연 시간을 비교한 벤치마크는 없다.

| 날짜 | 변경 사항 |
|---|---|
| 7월 2일 | Google BigQuery 수집과 증분 동기화 지원 |
| 8월 19일 | Knowledge Compilation과 네 가지 추론 모드를 갖춘 Agentic RAG 도입 |
| 9월 10일 | 사이트맵을 이용한 웹 콘텐츠 수집 지원 |
| 9월 29일 | 1.0.0-rc1 공개 |
| 11월 6일 | 1.0.0 공개 |
| 12월 7일 | 1.1.0 공개 |

## 5. 한계와 향후 과제 (Limitations and Future Work)

- README는 인용을 확인하는 기능을 소개하지만 환각(hallucination) 감소 폭과 모드별 검색 횟수는 공개하지 않는다.
- 문서 엔진과 파싱 작업량에 따라 자원 소요량이 달라진다. 권장 시작 사양으로 처리할 수 있는 문서 수나 동시 요청 수는 제시하지 않는다.
- 시스템 구성은 이미지로만 제시한다. 서비스 간 호출 순서나 데이터 전달 방식은 본문만으로 확정하기 어렵다.

## 6. 관련 연구 (Related Work)

- [[database/hkuds-rag-anything|RAG-Anything]]은 표와 이미지 등을 지식 그래프에 연결하는 과정을 다룬다.
- [[database/vectifyai-pageindex|PageIndex]]는 문서의 목차 트리를 탐색하는 별도 구현이다. RAGFlow의 출력 목록에도 같은 이름이 있지만 구현의 동일성은 확인되지 않는다.
- [[database/nirdiamant-rag-techniques|Advanced RAG Techniques]]는 문서 분할과 반복 검색 기법을 노트북 단위로 살펴볼 수 있는 자료다.

## 7. 용어집 (Glossary)

| 용어 | 뜻 |
|---|---|
| Knowledge Compilation | 문서나 데이터셋으로 재사용할 자료를 만드는 기능 |
| Agentic Retrieval | 복잡한 질문을 분석하고 여러 차례 검색해 근거를 검토하는 기능 |
| Thinking modes | 검색과 추론의 깊이를 지정하는 네 가지 설정 |
| DeepDoc | 오픈소스 1.0에서 지면 배치 분석, 광학 문자 인식, 표 인식에 CPU를 사용하는 구성 요소 |

## 8. 그림 후보 (Figure Candidates)

| id | 설명 | strategy | 검토 용도 |
|---|---|---|---|
| fig01 | GitHub Octoverse에 소개된 RAGFlow | manual | 프로젝트 소개 |
| fig02 | 문서의 chunking 결과를 확인하는 시연 | manual | 문서 분할 예시 |
| fig03 | 에이전트 워크플로 시연 | manual | 워크플로 예시 |
| fig04 | RAGFlow 시스템 구성도 | manual | 전체 구조 확인용 |

README의 대체 텍스트와 파일명을 기준으로 기록했다. 이미지와 시연 파일은 내려받지 않았다.
