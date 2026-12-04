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
source: iusztin-2026-build-an-llm-wiki-from.md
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
---

## 요약

“MCP 서버와 CLI 중 언제 어느 쪽을 쓰라고 내 노트에 적어 두었나?” Paul Iusztin의 위키는 이 질문을 받고 에이전트 연결 방식, CLI, MCP를 다룬 페이지 세 곳을 열었다. 각 페이지에는 여러 노트에서 추려 둔 내용과 출처 링크가 있다. 독자는 답을 읽다가 판단의 근거가 궁금한 문장에서 출발해 원래 노트까지 거슬러 갈 수 있다.

LLM 위키는 이 읽기 경로를 미리 만들어 둔 Markdown 파일 모음이다. 자료를 추가할 때 LLM이 원본 하나의 요점을 정리하고, 서로 다른 자료가 같은 주제를 다루면 두 설명을 한 페이지에 모은다. 다음 질문부터는 이 페이지를 다시 쓸 수 있다. 질문할 때마다 저장소나 긴 글을 처음부터 읽던 비용의 일부를 자료 수집 시점에 먼저 지불하는 셈이다.

| 실습 | 처음 생기는 기능 | 읽을 때 살펴볼 점 |
|---|---|---|
| 1. 로컬 노트 | 노트를 출처별로 정리하고 반복되는 주제로 연결한다. | 하나의 언급이 언제 독립 페이지가 되는가 |
| 2. 여러 자료 형식 | 기사, 저장소, 영상, Reddit 글을 같은 위키에서 다룬다. | 자료마다 달라야 하는 단계와 함께 처리할 수 있는 단계는 어디인가 |
| 3. 질문 기록 | 질문에서 얻은 답과 아직 답할 수 없는 문제를 남긴다. | 어떤 답이 새 자료로 수집될 만큼 가치가 있는가 |

## 배경

저자는 에이전트가 코드를 읽고 명령을 실행하는 환경을 조사하면서 Claude Code에 대형 저장소 7개를 비교해 달라고 했다. 소스를 한꺼번에 가리키자 답은 피상적이었다. 저장소 하나씩 노트를 작성한 뒤 비교시키면 나아졌지만, 자료가 바뀌거나 비슷한 질문을 할 때마다 어느 노트를 다시 정리해야 하는지 관리해야 했다. 기사나 영상의 설명까지 코드와 대조하려면 참고할 곳도 늘어났다.

이 문제에 적용한 방법이 Andrej Karpathy가 소개한 LLM 위키다. Markdown 파일 하나를 그래프의 노드로 보고, 다른 파일을 가리키는 링크를 두 노드 사이의 관계로 읽는다. 여러 글에서 같은 주제를 다루면 하나의 주제 페이지에 출처가 모인다. Obsidian은 이 관계를 그림으로 보여 준다. 에이전트는 일반 편집기에서도 열 수 있는 파일과 링크만으로 같은 경로를 따라간다.

## 실습 1. 로컬 노트 다섯 개로 위키 만들기

### 원본과 작성한 페이지의 역할

아래 그림은 쓰는 방향과 읽는 방향을 함께 보여 준다. 노트나 기사에서 시작하는 화살표를 따라가면 원본이 먼저 남고 그 원본에서 위키가 만들어진다. 질문을 받는 에이전트에서 시작하면 가공된 위키를 먼저 만난다. 원문의 표현이나 예외 조건까지 확인해야 할 때 사용할 원본은 그대로 남아 있다.

![[assets/iusztin-2026-build-an-llm-wiki-from/fig03.png]]
*Figure 3: 자료를 원본으로 보관하고 가공한 위키에서 질문에 답하는 경로 (Paul Iusztin, 2026)*

| 위치 | 내용 | 언제 읽거나 쓰는가 |
|---|---|---|
| `raw/` | 수집한 원본 사본과 첨부 파일 | 수집 시 보관하고 출처의 세부를 확인할 때 읽는다. |
| `wiki/sources/` | 원본별 요약, 주요 주장, 인용, 다른 페이지와의 관계 | 자료 하나를 수집할 때 출처 페이지 하나를 만든다. |
| `wiki/entities/`, `wiki/concepts/` | 여러 출처에서 다룬 대상과 개념의 종합 설명 | 한 주제에 관한 답을 찾을 때 먼저 읽는다. |
| `wiki/index.md` | 분류별 인덱스로 가는 링크와 페이지 수 | 에이전트가 질의를 시작할 때 연다. |
| `wiki/overview.md` | 위키 전체가 현재 무엇을 다루는지 설명하는 글 | 수집 후 LLM이 다시 작성한다. |
| `log.md` | 위키 루트에 두는 작업 이력 | 수집을 끝낼 때마다 새 항목을 덧붙인다. |

여기서 *대상*은 MCP나 FastMCP처럼 이름을 붙여 가리킬 수 있는 항목이고, *개념*은 에이전트 메모리처럼 여러 자료에 걸쳐 설명하는 아이디어다. 무엇을 대상이나 개념으로 추출할지 정하는 분류 체계가 ontology다. 예컨대 인물을 다루는 자료라면 사람과 조직을 별도 유형으로 둘 수 있다. 범위를 좁히면 중요한 언급을 놓치고, 너무 넓히면 한 번 나온 단어까지 페이지 후보가 된다.

### 한 번 나온 항목과 두 출처가 다룬 주제

원본을 복사할 때는 짧은 파일 식별자인 slug를 사용한다. 이미 수집한 식별자가 들어오면 중복 수집을 건너뛴다. 새 자료라면 LLM이 출처 페이지를 작성하고, 문서 머리의 구조화된 메타데이터인 frontmatter에 그 자료에서 추출한 대상과 개념을 적는다. 이때 후보 목록은 한 편에서 무엇을 읽었는지 보여 주는 기록이다.

독립 페이지의 기준은 **서로 다른 출처의 수**다. 한 노트에서 같은 단어가 여러 번 나와도 출처는 하나다. 실습에서는 Obsidian이 한 출처에서만 등장해 그 출처의 후보 목록에 머물렀다. 에이전트 메모리는 두 출처가 각각 다뤘으므로 두 설명을 종합한 `wiki/concepts/agent-memory.md`가 생겼다. 그림에서 두 개의 주황색 Agent Memory 상자가 한 파일로 모이는 이유다.

![[assets/iusztin-2026-build-an-llm-wiki-from/fig04.png]]
*Figure 4: 두 출처가 에이전트 메모리를 함께 다룰 때 개념 페이지가 생기는 과정 (Paul Iusztin, 2026)*

예시 개념 페이지의 `aliases`에는 다른 표현이, `sources`에는 근거가 된 두 출처 페이지의 링크가 있다. `related`는 MCP처럼 이어서 읽을 주제를 가리키고, `source_count`는 2다. 본문에는 정의와 주요 주장, 다른 주제와의 관계를 쓴다. 독자는 이름이 낯설 때 별칭을 확인하고, 주장의 근거가 필요할 때는 출처 링크를 따라갈 수 있다.

노트 한 편인 *The Future of MCP vs. Skills*에서는 대상 3개와 개념 4개를 추출했다. 실습 전체에서는 노트 5개를 수집해 출처 페이지 5개, 대상 4개, 개념 5개를 얻었다. 새 노트가 들어오면 출처 수는 다시 세되, 그 노트가 언급한 주제의 페이지만 갱신한다. 기존 노트의 내용이 바뀌었다면 원본 사본을 명시적으로 교체하고 출처 페이지와 거기에 연결된 종합 페이지를 다시 작성한다.

### 인덱스를 만드는 일과 페이지를 설명하는 일

에이전트가 파일을 적게 읽으려면 열기 전에 내용을 가늠할 수 있어야 한다. Python 스크립트는 출처, 대상, 개념 폴더마다 페이지의 제목과 한 줄 설명을 모아 인덱스를 만든다. 예를 들어 대상 인덱스에서 Claude Code는 터미널 기반 코딩 에이전트로, FastMCP는 MCP 서버와 클라이언트를 만드는 Python SDK로 소개된다. 에이전트는 두 파일을 모두 열기 전에 질문과 가까운 쪽을 고를 수 있다.

![[assets/iusztin-2026-build-an-llm-wiki-from/fig05.png]]
*Figure 5: 세 폴더의 인덱스에서 루트 인덱스를 만들고 개요와 로그를 갱신하는 순서 (Paul Iusztin, 2026)*

세 폴더를 묶는 루트 인덱스는 각 하위 인덱스와 페이지 수를 가리킨다. 아래 두 그림은 같은 위키에서 서로 다른 파일을 선택한 화면이다. 첫 화면에서 강조되는 선은 루트에서 각 분류로 가는 링크다. 다음 화면에서 개념 인덱스를 선택하면 개별 개념으로 가는 링크들이 드러난다. 전체 그래프를 훑는 일은 어느 단계에도 필요하지 않다.

![[assets/iusztin-2026-build-an-llm-wiki-from/fig06.png]]
*Figure 6: 루트 인덱스에서 각 분류 인덱스로 이어지는 직접 링크 (Paul Iusztin, 2026)*

![[assets/iusztin-2026-build-an-llm-wiki-from/fig07.png]]
*Figure 7: 개념 인덱스에서 개별 개념 페이지로 이어지는 직접 링크 (Paul Iusztin, 2026)*

이 작업을 수행하는 기본 스킬은 Markdown 파일 3개와 Python 스크립트 2개로 구성된다. LLM은 여러 자료가 같은 문제를 어떻게 설명하는지 해석하고, 스크립트는 식별자를 세고 목록을 재생성한다. 같은 출처 목록으로 같은 수와 같은 링크를 얻어야 하는 일을 코드에 맡긴 구분이다.

| 파일 | 역할 |
|---|---|
| `SKILL.md` | 위키 폴더를 찾고, 자료 추가 요청이나 입력 경로가 주어지면 수집으로, 일반 질문은 조회로 보낸다. |
| `CONVENTIONS.md` | 폴더 구조, 페이지 생성 기준, 링크와 로그 작성 규칙을 정한다. |
| `PAGES.md` | 유형별 페이지 양식을 정의한다. 저자는 Google의 Open Knowledge Format을 따라 유형, 이름, 설명을 기록한다. |
| `count_mentions.py` | 출처 페이지의 메타데이터에서 각 항목을 언급한 출처 수를 센다. |
| `build_index_md.py` | 페이지 메타데이터를 모아 인덱스들을 다시 작성한다. |

스킬을 호출하기 전에는 이름과 설명만 에이전트의 컨텍스트에 들어간다. 조회만 할 때는 문서 작성 양식까지 읽을 이유가 없다. 저자는 수집에는 Sonnet 5.5를, 여러 페이지를 연결해 답하는 질의에는 Opus 5.5를 사용했다. 두 작업에 서로 다른 모델을 배정한 구현 사례다.

### 질문 하나가 원본까지 내려가는 조건

**progressive disclosure**는 짧은 안내부터 읽고 답에 필요한 만큼만 상세 문서를 여는 방식이다. 이 위키의 검색에서는 한 단계에서 충분한 근거를 찾으면 거기에서 멈춘다. 그림 아랫줄의 화살표는 오른쪽의 개념 및 대상 페이지에서 왼쪽의 출처와 원본으로 향한다.

![[assets/iusztin-2026-build-an-llm-wiki-from/fig08.png]]
*Figure 8: 인덱스에서 종합 페이지로 좁혀 가다가 필요할 때 원본까지 내려가는 탐색 순서 (Paul Iusztin, 2026)*

1. 루트 인덱스를 열고 질문과 관계있는 하위 인덱스 1~2개를 고른다. 각 항목의 한 줄 설명을 읽으며 조사할 페이지를 좁힌다.
2. 관련 페이지 1~3개를 연다. 여러 노트를 종합한 개념이나 대상 페이지를 우선한다. MCP와 CLI를 비교한 질문에서는 두 기술의 페이지에 연결 방식 페이지를 더해 답했다.
3. 종합 설명만으로 판단하기 어려우면 링크된 출처 페이지를 읽는다. 직접 인용이나 원래 문맥까지 필요하면 그때 원본을 연다. 답에는 근거 페이지를 표시하고, 위키가 답할 수 없는 부분도 밝힌다.

이는 외부 자료에서 근거를 찾아 응답을 작성하는 RAG를 파일로 구현한 사례다. 저자는 관련 페이지 1~3개를 고르는 일을 검색 결과 상위 몇 개를 취하는 것에 비유한다. 다음 링크를 열 때마다 파일을 하나씩 읽으므로 탐색이 깊어질수록 지연도 늘어난다. 그래프 데이터베이스라면 이웃 노드들을 한 번의 요청으로 가져올 수 있는 지점이다.

## 실습 2. 서로 다른 자료를 한 위키에서 읽기

### 다섯 가지 입력의 공통 형식

기사와 Git 저장소는 가져오는 방법이 다르지만 둘 다 출처와 보관 위치를 기록할 수 있다. 실습에서는 각 입력에 맞는 어댑터가 주소 하나를 받아 원본 자료 하나와 공통 형식의 수집 기록을 만든다. 기록에는 출처 유형, 원래 경로, 제목, 저자, 발행일, 보관 경로가 담긴다. 뒤에서 출처 페이지를 쓰는 쪽은 자료가 어느 서비스에서 왔는지 다시 판별할 필요가 없다.

![[assets/iusztin-2026-build-an-llm-wiki-from/fig09.png]]
*Figure 9: 다섯 종류의 입력을 원본과 공통 수집 기록으로 변환하는 어댑터 (Paul Iusztin, 2026)*

| 입력 | 수집 방법 | 보관한 자료를 다루는 방식 |
|---|---|---|
| 로컬 파일 | `cp`로 복사 | 로컬 노트의 원문을 요약한다. |
| 웹 기사 | 웹에서 HTML을 가져와 본문 정리 | 본문과 발행 정보를 사용한다. |
| 코드 저장소 | 얕은 복제 | 파일 트리를 보관하고 먼저 구조 개요를 작성한다. |
| YouTube 영상 | 전용 스크립트로 API 조회 | 수집 결과를 공통 출처 형식으로 넘긴다. |
| Reddit 스레드 | 전용 스크립트로 API 조회 | 스레드를 원본 자료 단위로 기록한다. |

코드 저장소에는 별도 작성 규칙이 있다. 파일 수가 많고 어떤 부분을 자세히 읽어야 할지는 나중의 질문에 달려 있기 때문이다. 처음에는 `wiki/repos/<repo>/ARCHITECTURE.md`에 짧은 구조 설명만 쓴다. 구현의 세부가 필요해지면 복제해 둔 저장소에서 확인한다. 저자가 Readwise에 저장한 글과 Obsidian 노트, GitHub에서 별표를 붙인 저장소를 한 위키로 모아도 각 자료의 원래 형태가 남는 이유다.

### 출처 요약이 모두 끝나야 하는 이유

자료를 가져오고 각 자료의 출처 페이지를 쓰는 작업은 서로 독립적이다. 기사 한 편의 요점을 쓰기 위해 다른 저장소의 복제가 끝나기를 기다릴 필요가 없다. 반면 같은 주제를 몇 개의 출처가 공유하는지는 모든 출처 페이지가 준비되어야 판정할 수 있다. 그림 가운데 회색 영역이 이 대기 지점이다.

![[assets/iusztin-2026-build-an-llm-wiki-from/fig10.png]]
*Figure 10: 각 출처의 요약을 병렬로 작성하고 모두 모인 뒤 여러 출처를 종합하는 순서 (Paul Iusztin, 2026)*

예를 들어 먼저 처리된 노트 하나에서만 어떤 개념이 추출되었다고 하자. 두 번째 노트의 요약이 끝나기 전에 종합을 시작하면 그 개념은 출처 하나짜리 후보로 보인다. 두 번째 노트에도 같은 개념이 있으면 독립 페이지를 만들 조건이 충족된다. 따라서 출처 페이지까지는 자료별로 동시에 쓰고, 모두 모인 뒤에는 기준을 넘긴 주제별로 다시 나눠 동시에 쓴다. 전체를 설명하는 개요는 마지막에 작성한다.

아래는 같은 방식을 서로 다른 규모에 적용한 두 화면이다. 실습 위키에는 출처 14개와 노드 17개가 있다. 책 집필에 쓴 위키의 초기 화면에는 출처 135개와 노드 120개가 있다. 점과 선의 밀도는 달라지지만 파일을 찾는 출발점은 여전히 루트 인덱스다. 이 화면에서 확인할 수 있는 수치는 자료 규모이며 답변 정확도는 별도로 평가해야 한다.

![[assets/iusztin-2026-build-an-llm-wiki-from/fig01.png]]
*Figure 1: 출처 14개에서 노드 17개를 만든 실습 위키의 연결 구조 (Paul Iusztin, 2026)*

![[assets/iusztin-2026-build-an-llm-wiki-from/fig02.png]]
*Figure 2: 출처 135개와 노드 120개가 모인 집필 위키의 초기 구조 (Paul Iusztin, 2026)*

## 실습 3. 질문에서 다시 쓸 지식 남기기

질문은 기존 문서에서 이해하기 어려웠던 부분을 알려 준다. 저자는 독자에게 설명할 글을 쓰면서 자신이 여러 자료를 대조해야만 이해한 부분을 남겨 두고 싶었다. 세 번째 실습은 질문을 받을 때마다 `questions/`에 관련 기록을 가리키는 짧은 페이지를 만든다. 재사용할 답은 `notes/`에, 현재 자료로 풀 수 없는 문제는 `open-questions.md`에 모은다.

![[assets/iusztin-2026-build-an-llm-wiki-from/fig11.png]]
*Figure 11: 질문 기록과 종합 노트, 미해결 질문을 기존 위키에 배치한 구조 (Paul Iusztin, 2026)*

| 질문에 답한 결과 | 남기는 기록 | 다음 질문과의 관계 |
|---|---|---|
| 개념 하나로 설명 가능 | 질문을 기록하고 답은 대화에 남긴다. | 같은 설명을 담은 페이지가 계속 늘어나는 일을 줄인다. |
| 둘 이상의 페이지를 종합했거나 사용자가 저장을 요청함 | 종합한 답을 노트로 남긴다. | 비슷한 질문이 다시 나오면 노트를 보강할 수 있다. |
| 위키의 근거로 답할 수 없음 | 미해결 질문 목록에 적는다. | 어떤 자료가 더 필요한지 확인할 수 있다. |
| 저장소 구조 개요로 답할 수 없어 실제 코드를 조사함 | 저장소별 상세 노트를 만들고 수집 과정에 다시 보낸다. | 새 출처로 집계되면 관련 개념이 독립 페이지의 기준에 도달할 수 있다. |

![[assets/iusztin-2026-build-an-llm-wiki-from/fig12.png]]
*Figure 12: 질문 한 건이 답변, 종합 노트, 미해결 질문, 저장소 노트로 이어지는 조건 (Paul Iusztin, 2026)*

그림에서 수집 단계로 되돌아가는 화살표는 저장소 상세 노트에서만 출발한다. 기존 위키 페이지 두 편을 읽어 정리한 답은 이미 보유한 출처를 다르게 조합한 결과다. 반면 구조 개요로 답하지 못해 코드를 직접 조사한 기록에는 위키에 없던 구현 근거가 들어간다. 둘을 구분하면 같은 근거를 여러 번 요약한 일을 여러 독립 출처가 확인한 것으로 잘못 셀 가능성이 줄어든다. 다만 저자는 여러 페이지를 종합했다는 이유만으로 노트를 매번 만들면 잡음도 늘어난다고 보며 저장 기준을 조정 중이다.

## 실제 사용 범위와 한계

저자의 가장 큰 사례는 책 집필이다. 총 12장 중 5장을 쓰던 시점에 조사용 위키에는 원본 출처 196개, 저장소 7개, 노드 399개가 있었다. 앞의 그림 2는 이보다 이른 시점의 화면이다. 저자는 약 350쪽짜리 초고의 장 사이 관계를 다루는 위키를 따로 두었다. 자료에서 어떤 주장의 근거를 찾는 질문과 “앞 장에서 문서 분할 전략을 이미 자세히 설명했나?”처럼 원고의 중복을 확인하는 질문은 참고할 문서가 다르기 때문이다.

| 조건 | 저자가 설명한 판단 근거 |
|---|---|
| 한 프로젝트에서 자료를 반복해 비교함 | 수집할 때 투자한 요약 비용을 이후 여러 질문에서 나눠 쓸 수 있다. 집필이나 기능 조사처럼 일이 끝나면 프로젝트 위키도 정리할 수 있다. |
| 파일 묶음에 한 번만 질문함 | 모든 출처를 읽고 페이지를 만드는 데 드는 시간과 토큰을 회수하기 어렵다. |
| 출처가 1,000개를 넘거나 대규모 제품을 운영함 | 파일을 연달아 읽는 지연과 수집 관리 비용이 커질 수 있다. 저자는 수백만 사용자의 장기 메모리에는 데이터베이스를 권한다. |
| 코드베이스 전체를 위키로 변환함 | 코드가 이미 탐색 가능한 구조를 갖추고 있고 새 커밋이 나올 때마다 설명을 다시 맞춰야 한다. |

검색 품질에 관해 저자가 확인한 범위는 자신이 아는 주제에서 답을 읽고 근거와 대조한 정도다. 관련 페이지를 얼마나 빠짐없이 찾았는지, 같은 질문에서 토큰이나 응답 시간을 얼마나 줄였는지는 측정값이 없다. 출처 1,000개 역시 성능이 급변하는 실험 임계값이 아니다. 원문은 규모가 커지면 파일 기반 수집과 검색을 관리하기 어려워질 수 있다는 경험적 판단으로 이 수를 제시한다.

## 핵심 용어

| 용어 | 뜻 |
|---|---|
| 출처 페이지 | 원본 하나에서 중요한 주장과 인용, 관련 주제를 뽑아 적은 문서 |
| 대상과 개념 | 도구처럼 가리킬 수 있는 항목과 여러 자료에서 설명하는 아이디어를 나누는 실습의 두 분류 |
| 출처 수 기준 | 같은 주제의 독립 페이지를 만들 만큼 근거가 모였는지 결정하는 값. 기본값은 서로 다른 출처 2개다. |
| progressive disclosure | 인덱스의 짧은 설명으로 후보를 고른 뒤 근거가 부족할 때만 더 자세한 문서를 여는 방식 |
| 저장소 노트 | 구조 개요로 해결하지 못한 질문을 코드에서 확인해 위키 수집에 다시 반영하는 상세 기록 |

## 관련 페이지

- [[applications/kmyu-2026-llm-wiki-pattern-synthesis|Karpathy의 LLM Wiki 패턴]]은 위키를 장기적으로 축적하는 설계와 운영상 쟁점을 다룬다.
- [[applications/datasciencedojo-2026-llm-wiki-by-andrej-karpathy|LLM Wiki 입문 튜토리얼]]은 직접 로컬 위키를 만드는 과정을 여섯 단계로 안내한다.
- [[applications/liu-2026-rag-llm-wiki-or-gbrain|RAG, LLM Wiki와 GBrain의 선택 기준]]은 검색, 사전 종합, 실행이라는 용도에 따라 저장 방식을 비교한다.
