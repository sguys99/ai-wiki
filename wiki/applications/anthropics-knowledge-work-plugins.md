---
title: "Knowledge Work Plugins"
type: repo
year: 2026
category: applications
source: anthropics-knowledge-work-plugins.md
raw_path: raw/repos/anthropics-knowledge-work-plugins.md
raw_filename: "anthropics-knowledge-work-plugins.md"
source_collection: external
org: "anthropics"
repo: "knowledge-work-plugins"
url: "https://github.com/anthropics/knowledge-work-plugins"
revision: "ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25"
license: "Apache-2.0"
tags: [claude-cowork, claude-code, plugins, agent-skills, mcp]
---

## 요약

영업 담당자가 매번 통화 전에 “지난 상담에서 고객이 확답한 내용과 이번에 물어볼 내용을 나눠 줘”라고 요청한다고 하자. 팀은 이 준비 절차를 `sales` 플러그인에 한 번 적어 두고, 고객 기록을 가져올 서비스도 지정할 수 있다. 담당자는 다음 통화 때 `/sales:call-prep`으로 준비를 시작한다.

**Knowledge Work Plugins**는 이렇게 한 직무에 필요한 업무 지침과 서비스 연결, 자주 쓰는 명령을 묶어 배포하는 Anthropic의 저장소다. [이 글에서 다루는 README](https://github.com/anthropics/knowledge-work-plugins/blob/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/README.md)에는 플러그인 11종이 실려 있다. Claude Cowork용으로 만들었으며 Claude Code에서도 쓸 수 있다. 라이선스는 Apache-2.0이다.

## 영업 통화 준비 예시

고객의 지난 상담 기록 한 줄을 다음 통화에서 쓸 메모로 바꾸는 과정을 살펴본다. 아래 고객 기록과 메모 형식은 팀이 정할 수 있는 업무 절차를 설명하기 위해 구성한 예시다.

> 고객은 4월에 시범 도입을 시작하고 싶다고 했다. 참여 인원은 내부 논의 후 알려 주기로 했다.

영업팀이 통화 준비 지침에 “고객의 희망 사항과 확정한 내용을 구분하고, 답을 받지 못한 항목은 다음 통화에서 물을 질문으로 적는다”라고 썼다고 하자. 이 지침을 적용하면 같은 기록에서 다음과 같은 메모를 만들 수 있다.

| 구분 | 통화 준비 메모 | 판단 근거 |
|---|---|---|
| 고객의 희망 사항 | 시범 도입 희망 시기는 4월이다. | ‘시작하고 싶다’는 표현만으로 시작일을 확정할 수 없다. |
| 고객이 약속한 일 | 내부 논의 후 참여 인원을 알려 주기로 했다. | ‘알려 주기로 했다’는 약속에는 회신 기한이 없다. |
| 이번에 물어볼 질문 | 시범 도입에 몇 명이 참여할 예정인가요? | 기록에 인원수가 없다. |

여기서 4월은 시범 도입을 희망하는 달이다. 고객이 참여 인원을 알려 줄 기한으로 4월을 적으면 원문에 없는 약속이 생긴다. 이처럼 팀의 지침은 상담 기록에 적힌 날짜를 어느 항목에 쓸 수 있는지 판단하는 데도 쓰인다.

통화 직전에 고객이 “시범 도입에는 열 명이 참여합니다”라고 회신했다고 하자. 이 내용을 반영하면 참여 인원은 확정된 정보로 옮겨 가고, 인원수를 묻는 질문은 메모에서 빠진다. 시작일은 여전히 정해지지 않았으므로 “4월 중 언제 시작하면 될까요?”라는 질문을 남길 수 있다.

두 메모를 비교하면 플러그인에 저장할 내용과 매번 새로 읽을 내용을 구별할 수 있다. 고객마다 달라지는 인원과 날짜는 상담 기록에 남긴다. 팀이 공유할 스킬에는 어떤 답을 받았을 때 질문을 지우고 무엇을 다시 확인할지 적는다.

## 플러그인의 구성

**스킬**은 Claude가 관련 요청을 받았을 때 자동으로 참고하는 직무 지식과 절차다. 앞의 예시에서 ‘희망 사항과 확정한 내용을 구분한다’는 기준이 스킬에 적을 내용이다. **슬래시 커맨드**는 사용자가 특정 작업을 이름으로 지정해 시작하는 명령이다.

**커넥터**는 플러그인을 고객 관리 시스템이나 데이터 웨어하우스 같은 외부 서비스에 연결한다. 이때 쓰는 MCP는 Claude가 외부 도구와 데이터에 접근하는 방식을 정한 프로토콜이다. 예를 들어 영업팀이 HubSpot에 상담 기록을 보관한다면, 커넥터로 HubSpot에 연결하고 스킬에 적어 둔 기준에 따라 기록을 정리할 수 있다.

| 플러그인 내부 경로 | 담당하는 내용 | 이용 시점 |
|---|---|---|
| `.claude-plugin/plugin.json` | 개별 플러그인을 설명하는 매니페스트 | 플러그인을 구성할 때 |
| `.mcp.json` | MCP를 통한 외부 서비스 연결 설정 | 팀에서 쓰는 도구에 연결할 때 |
| `commands/` | 사용자가 이름으로 호출하는 작업 | 세션에서 특정 작업을 직접 시작할 때 |
| `skills/` | 직무 지식, 권장 방식, 단계별 절차 | Claude가 관련 요청을 처리할 때 |

매니페스트는 플러그인 하나의 정보를 담은 파일이다. 저장소 전체의 플러그인 목록은 `.claude-plugin/marketplace.json`에 있고, 개별 플러그인의 설명은 각 플러그인 폴더 아래 `.claude-plugin/plugin.json`에 있다.

README는 일부 작업을 나눠 맡는 서브에이전트도 플러그인에 묶을 수 있다고 설명한다. 다만 위 표의 공통 디렉터리 예시에는 서브에이전트의 경로나 역할까지 나오지 않는다. 팀은 Markdown과 JSON 파일을 편집해 플러그인 구성을 바꿀 수 있으며 별도 빌드 단계는 없다.

## 직무별 플러그인 선택

플러그인을 고를 때는 **업무가 끝나면 무엇을 받아야 하는지** 먼저 정한다. 같은 고객의 정보를 HubSpot에서 찾더라도 다음 영업 통화에서 쓸 메모가 필요하면 `sales`가 맞는다. 고객이 접수한 문의를 분류하고 답변 초안을 작성하려면 `customer-support`가 맞는다.

재무팀과 데이터팀이 BigQuery를 함께 사용하는 경우도 마찬가지다. 계정 대사는 장부의 금액을 다른 기록과 대조해 차이가 있는지 확인하는 일이다. 이 작업은 `finance`가 다룬다. 거래 내역을 뽑을 SQL이나 분석 결과를 보여 줄 대시보드가 필요하면 `data`를 선택한다.

### 직무별 업무와 연결 서비스

아래 표의 마지막 열에는 README가 나열한 연결 대상 중 일부를 실었다. 팀은 이 가운데 실제로 쓰는 서비스에 맞춰 연결을 설정한다.

| 플러그인 | 맡기는 업무 | README에 나온 커넥터 예시 |
|---|---|---|
| `productivity` | 할 일, 일정, 일상 업무와 개인 업무 맥락 관리 | Slack, Notion, Asana, Microsoft 365 |
| `sales` | 잠재 고객 조사, 통화 준비, 영업 기회 검토, 연락 문안과 경쟁사 대응 자료 작성 | HubSpot, Close, Clay, Fireflies |
| `customer-support` | 문의 분류, 답변 초안 작성, 상위 지원팀에 전달할 자료 정리, 해결 사례의 지식 문서화 | Intercom, HubSpot, Guru, Jira |
| `product-management` | 제품 명세와 로드맵 작성, 사용자 조사 종합, 이해관계자에게 진행 상황 공유 | Linear, Figma, Amplitude, Pendo |
| `marketing` | 브랜드 문체에 맞는 콘텐츠 작성, 캠페인 기획, 채널별 성과 보고 | Canva, Figma, Ahrefs, Klaviyo |
| `legal` | 계약 검토, 비밀유지계약 분류, 규정 준수와 위험 검토, 표준 답변 작성 | Box, Egnyte, Jira, Microsoft 365 |
| `finance` | 분개 준비, 계정 대사, 재무제표 작성, 차이 분석, 결산 및 감사 지원 | Snowflake, Databricks, BigQuery |
| `data` | SQL 작성, 통계 분석, 대시보드 작성, 공유 전 분석 결과 검증 | BigQuery, Definite, Hex, Amplitude |
| `enterprise-search` | 하나의 질의로 사내 이메일, 채팅, 문서, 위키 검색 | Slack, Notion, Guru, Microsoft 365 |
| `bio-research` | 전임상 연구를 위한 문헌 검색과 생명과학 데이터베이스 활용 | PubMed, bioRxiv, ClinicalTrials.gov |
| `cowork-plugin-management` | 조직에 맞는 플러그인 작성 또는 기존 플러그인 수정 | 기재 없음 |

### 한 고객을 두고 여러 업무를 처리하는 경우

통화 준비에는 고객 기록을 찾는 일과 다음 일정을 관리하는 일도 따라온다. 예를 들어 동료가 고객의 회신을 공유했는데 Slack에 올렸는지 Notion에 옮겼는지 기억나지 않는다면 `enterprise-search`로 두 서비스에 걸쳐 자료를 찾을 수 있다. 이때 필요한 결과는 고객이 실제로 무엇을 말했는지 확인할 수 있는 원문이다.

회신을 찾은 뒤에는 `sales`로 다음 통화에서 확인할 사항을 정리한다. 통화가 끝나고 금요일까지 견적서를 보내기로 했다면 그 약속을 개인 할 일과 일정에 반영하는 작업은 `productivity`에 맡길 수 있다.

이 예시는 담당자가 업무에 따라 플러그인을 골라 쓰는 방법을 보여 준다. README에는 세 플러그인이 앞 작업의 결과를 자동으로 주고받는다는 설명이 없다.

## 설치와 첫 실행

Cowork에서는 [플러그인 카탈로그](https://claude.com/plugins/)에서 필요한 플러그인을 골라 설치한다. Claude Code에서는 설치할 플러그인 목록을 제공하는 마켓플레이스를 먼저 등록한다. 다음은 영업 플러그인을 설치하는 README의 예시다.

```bash
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install sales@knowledge-work-plugins
```

첫 줄은 Claude Code가 `anthropics/knowledge-work-plugins`에서 설치할 항목을 찾을 수 있게 한다. 둘째 줄의 `sales@knowledge-work-plugins`에서 `@` 앞은 설치할 플러그인 이름이고 뒤는 그 플러그인을 찾을 마켓플레이스 이름이다. 이 두 줄을 실행하면 11종 가운데 `sales` 하나가 설치된다.

### 설치 후 작업을 시작하는 방법

설치 후 사용자가 “다음 고객 통화를 준비해 줘”라고 요청하면 Claude는 요청과 관련된 스킬을 자동으로 참고할 수 있다. 사용자가 통화 준비 작업을 직접 지정하려면 세션에서 `/sales:call-prep`을 입력한다. 슬래시 커맨드에서 콜론 앞의 `sales`는 플러그인 이름이고 뒤의 `call-prep`은 그 안에서 실행할 작업 이름이다.

커맨드를 지정한 경우에도 이번 통화의 대상과 목적은 따로 알려 줄 필요가 있다. 예를 들어 “시범 도입 인원에 관한 최신 회신을 반영하고 아직 답이 없는 일정만 정리해 줘”라는 요청은 이번에 확인할 범위를 좁힌다. 매번 공통으로 적용할 판단 기준은 스킬에 남겨 둔다.

아래의 각 커맨드는 해당 플러그인을 설치한 세션에서 쓴다.

| 실행하려는 작업 | 슬래시 커맨드 |
|---|---|
| 고객과의 통화 준비 | `/sales:call-prep` |
| 계정 대사 | `/finance:reconciliation` |
| 데이터 질의 작성 | `/data:write-query` |
| 제품 명세 작성 | `/product-management:write-spec` |

## 팀의 업무 방식 반영

영업팀은 고객 기록을 가져올 서비스와 통화 전에 확인할 항목을 따로 정할 수 있다. README의 「How Plugins Work」와 「Making Them Yours」를 바탕으로 변경할 내용에 따라 수정할 파일을 정리했다.

| 바꾸려는 내용 | 수정할 파일 |
|---|---|
| 연결할 업무 서비스 | `.mcp.json` |
| 사내 용어와 조직별 역할 | `skills/`의 스킬 파일 |
| 업무 순서와 확인 항목 | `skills/`의 스킬 파일 |

예를 들어 영업팀이 HubSpot에서 Close로 옮기면 `.mcp.json`에서 연결 대상을 바꾼다. 고객의 희망 사항과 확정한 내용을 구분한다는 기존 지침은 그대로 쓸 수 있다. 이때 “다음 통화에서 물을 질문마다 담당자를 적는다”라는 규칙도 추가하려면 `skills/`의 통화 준비 스킬을 함께 수정한다.

### 기존 플러그인 수정과 새 플러그인 작성

팀이 수정한 플러그인을 공유하면 여러 담당자가 같은 용어와 절차를 재사용할 수 있다. 예를 들어 고객 지원팀은 어떤 문의를 상위 지원팀으로 넘길지, 그때 어떤 정보를 함께 전달할지를 `customer-support`의 스킬에 기록할 수 있다. 팀의 역할 분담이 바뀌면 이 절차를 수정해 공유한다.

기존 목록에 없는 직무를 맡을 팀이라면 별도 플러그인을 만들 수 있다. README는 공통 디렉터리 구조를 따라 파일을 직접 작성하는 방법과 `cowork-plugin-management`로 플러그인을 만드는 방법을 안내한다. 후자는 기존 플러그인을 조직의 도구와 절차에 맞게 수정할 때도 쓸 수 있다.

## 배포 범위와 한계

이 저장소에는 Anthropic이 직접 제작한 플러그인만 실려 있다. 다른 제작자의 플러그인까지 찾으려면 [전체 디렉터리](https://claude.ai/plugins)를 이용한다. Anthropic은 이 저장소의 pull request를 적극적으로 관리하지 않으며 외부 제작자에게는 [플러그인 제출 페이지](https://claude.ai/directory/manage)를 안내한다.

README에서 확인할 수 있는 범위는 각 플러그인이 지원하는 업무와 연결 가능한 서비스, 공통 설치법과 수정 방법까지다. 예를 들어 `sales`가 HubSpot을 지원한다는 사실만으로는 설치 직후 어느 고객의 어떤 기록을 읽을 수 있는지 알 수 없다. 서비스별 인증 절차와 개별 커맨드의 기본 출력 양식은 루트 README에 나오지 않는다.

Anthropic은 팀의 업무 기준을 공유하면 결과의 일관성을 높일 수 있다고 설명한다. 다만 업무별 정확도, 절약한 시간, 조직별 적용 결과를 측정한 벤치마크는 제시하지 않는다.

## 핵심 용어

| 용어 | 뜻 |
|---|---|
| 직무별 플러그인 | 한 직무의 스킬, 실행할 작업, 서비스 연결 등을 함께 설치하는 단위 |
| 마켓플레이스 | Claude Code에서 설치할 플러그인 목록을 제공하는 곳 |
| 커넥터 | 플러그인에서 업무 서비스에 접근할 수 있게 하는 MCP 연결 |
| 슬래시 커맨드 | 세션에서 이름으로 특정 작업을 시작하는 명령 |

## 관련 페이지

- [[agents/agentskills-agentskills|Agent Skills 규격]]에서 플러그인의 한 구성 요소인 스킬의 폴더 구조와 로딩 방식을 확인할 수 있다.
- [[overviews/agent-skills-overview|Agent Skills 규격과 생태계 지도]]는 스킬의 설계 배경과 다른 활용 사례를 함께 다룬다.
