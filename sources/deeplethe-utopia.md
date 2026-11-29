---
title: "Utopia"
type: repo
year: 2026
category: database
raw_path: raw/repos/deeplethe-utopia.md
raw_filename: "deeplethe-utopia.md"
source_collection: external
org: "deeplethe"
repo: "utopia"
url: "https://github.com/deeplethe/utopia"
revision: "04b5e2418d9b5e7370fc037c8c629b2e9c7cefa9"
license: "Apache-2.0"
tags: [knowledge-graph, ontology, bitemporal, hybrid-search, text-to-sql, mcp]
figures:
  - id: fig01
    label: Utopia banner
    kind: figure
    raw: https://raw.githubusercontent.com/deeplethe/utopia/04b5e2418d9b5e7370fc037c8c629b2e9c7cefa9/assets/banner.webp
    caption: "Utopia 프로젝트 소개 배너"
    strategy: manual
    curated: false
  - id: fig02
    label: Star History
    kind: figure
    raw: https://raw.githubusercontent.com/deeplethe/utopia/assets/assets/star-history-light.svg
    caption: "GitHub 별 개수의 변화 추이, 밝은 화면용"
    strategy: manual
    curated: false
  - id: fig03
    label: Star History (dark)
    kind: figure
    raw: https://raw.githubusercontent.com/deeplethe/utopia/assets/assets/star-history.svg
    caption: "GitHub 별 개수의 변화 추이, 어두운 화면용"
    strategy: manual
    curated: false
---

## 한 줄 요약 (One-line Summary)

Utopia는 기업 문서에서 사실을 추출해 언제 유효했고 언제 시스템이 알게 됐는지 기록하고, 답의 근거가 된 원문과 정정 이력을 함께 조회하는 지식 관리 애플리케이션이다.

## 1. 자료 정보 (Document Information)

| 항목 | 내용 |
|---|---|
| 제작과 배포 | DeepLethe, Apache-2.0 |
| 수집 기준 | 2026년 11월 26일 커밋 `04b5e24`의 영문 README. 프로젝트가 밝힌 개발 단계는 v0.1이다. |
| 자료 성격 | 설계 철학, 사용 사례 네 가지, 현재 기능, Docker 설치법, 개발 계획을 소개한다. |

## 2. 주요 기여 (Key Contributions)

- **이력 보존.** 이중 시간 지식 그래프는 사실이 성립한 기간과 시스템이 그 사실을 알고 있던 기간을 함께 기록한다. 정정하면 이전 판의 기록을 닫고 새 판과 연결한다.
- **지식 검토.** ontology는 지식베이스에서 쓸 개념, 관계, 제약을 정한 체계다. 에이전트가 업무 문서를 참고해 판단하고 확신이 낮거나 제약과 충돌하는 사례는 사람이 검토한다.
- **근거 조회.** 사용자는 답변의 인용에서 원문 구절을 열 수 있다. MCP는 외부 에이전트가 지식베이스의 도구를 쓰는 표준 인터페이스다. 에이전트는 날짜가 붙은 사실을 읽고, 기록할 내용은 사람에게 제안한다.

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

| 단계 | 처리 방식 |
|---|---|
| 수집 | 문서, 표, 웹 자료를 가져온다. 스캔에는 MinerU 또는 Ark 시각 모델을, 녹음에는 화자를 구분하는 전사 모델을 쓴다. rc7부터 구조화된 관측값은 관측 시각과 함께 직접 보낼 수 있다. |
| 개념과 대상 정리 | 다섯 가지 기본 어휘 묶음에서 필요한 것을 고른다. 사람이나 조직 같은 개별 대상을 뜻하는 entity의 중복은 이름과 별칭, 임베딩 유사도, 모델 판정 순으로 확인한다. 병합은 되돌릴 수 있다. |
| 검증과 추론 | ontology 자체의 모순을 먼저 확인한다. 직접 기록한 사실끼리의 충돌과 공리 위반에는 서로 다른 처리 방법이 있다. 공리로 새 사실을 유도하는 기능은 기본값이 꺼져 있고 직접 기록과 충돌하면 직접 기록을 우선한다. |
| 검색과 질의 | 질의(query)는 알고 싶은 내용을 시스템에 요청하는 것이다. Tantivy의 전문 검색 순위와 pgvector의 벡터 검색 순위를 RRF로 결합한다. 외부 DB는 테이블과 ontology의 대응을 사람이 확인한 뒤 문서와 함께 질의할 수 있다. |
| 운영과 감사 | Rust 실행 파일과 PostgreSQL로 구성하며 작업 대기열도 DB 테이블에 둔다. 추가 전용 원장에 승인, 거절, 병합, 병합 취소, 그래프 재구축을 기록한다. |

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

계약 코퍼스는 특정 날짜에 유효했던 지급 조건과 당사자, 근거 문장을 찾는 사례를 제공한다. 시간 질의응답 벤치마크는 실제 담당자와 당시에 알려졌던 담당자를 구별하는 능력을 평가한다. README에는 두 과제의 점수가 없다.

제작진은 연결 DB의 질의에 쓰는 Ontology2SQL이 BIRD Mini-Dev의 SQLite와 PostgreSQL에서 최고 수준이라고 설명하고 제출 자료를 연결한다. 이 주장의 평가 대상은 SQL 생성 기법이다. Utopia 전체의 추출 정확도나 처리량 측정값은 제시하지 않는다.

## 5. 한계와 향후 과제 (Limitations and Future Work)

- 데이터베이스 마이그레이션은 앞으로만 진행한다. README는 운영 이미지를 특정 버전으로 고정하고 업그레이드 전 DB와 `data` 디렉터리를 함께 백업하도록 안내한다.
- 의사결정 재현, 업무 규칙에 따른 분류, 에이전트 실행 전 규칙 검사, MCP 기반 메모리, OIDC SSO, 문서 10만 건 벤치마크는 로드맵 항목이다.
- Feishu와 MaxCompute 연결도 계획에 있다. Trino를 통한 Iceberg와 Delta Lake 연결, Databricks, Snowflake는 구현했으며 실제 클러스터 검증을 기다린다고 밝힌다.

## 6. 관련 연구 (Related Work)

- [[agents/getzep-graphiti|Graphiti]]는 시간에 따라 바뀌는 사실을 에이전트 메모리에 보존하는 사례다.
- [[database/nvidia-auto-ontology|Auto Ontology]]는 데이터베이스 구조와 업무 용어를 대응시켜 SQL 생성에 활용하는 사례다.

## 7. 용어집 (Glossary)

| 용어 | 자료에서의 의미 |
|---|---|
| Bitemporal graph | 사실의 유효 기간과 시스템이 그 사실을 알고 있던 기간을 함께 담는 그래프 |
| Ontology pack | 새 지식베이스의 초기 어휘로 고르는 개념과 관계의 묶음 |
| Review | 확신이 낮은 추출, 중복 후보, 제약 위반을 사람이 판정하는 대기열 |
| Decision ledger | 누가 언제 무엇을 승인하거나 바꿨는지 당시 대상의 상태와 함께 보존하는 원장 |
| Ontology2SQL | 업무 개념과 테이블의 대응을 이용해 질문을 SQL로 바꾸는 기법 |

## 8. 그림 후보 (Figure Candidates)

| id | 설명 | strategy | 용도 |
|---|---|---|---|
| fig01 | 프로젝트 배너 | manual | 프로젝트 식별 |
| fig02 | 별 개수 추이, 밝은 화면 | manual | 저장소 관심도 |
| fig03 | 별 개수 추이, 어두운 화면 | manual | 같은 차트의 화면 테마 변형 |
