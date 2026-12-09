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

영업 담당자가 고객과의 통화를 준비할 때는 고객 정보가 있는 서비스와 팀의 통화 준비 절차가 함께 필요하다. Anthropic의 `sales` 플러그인은 두 가지를 한 단위로 배포한다. 담당자는 Claude에서 `/sales:call-prep`을 호출하고, 팀은 고객 정보를 가져올 서비스와 Claude가 참고할 업무 지침을 파일로 관리한다.

Knowledge Work Plugins는 이런 방식으로 구성한 Anthropic의 플러그인 11종을 모은 저장소다. Claude Cowork용으로 만들었으며 Claude Code에서도 쓸 수 있다. 라이선스는 Apache-2.0이다.

## 플러그인의 구성

스킬은 Claude가 해당 업무를 맡을 때 참고하는 지식과 절차다. 예를 들어 영업팀이 잠재 고객을 조사할 때 어떤 내용을 확인하는지 스킬에 적어 두면, 관련 요청을 받을 때 Claude가 그 절차를 참고한다. 사용자가 작업을 이름으로 지정해 시작하는 방식은 슬래시 커맨드라고 한다.

커넥터는 플러그인을 고객 관리 시스템이나 데이터 웨어하우스 같은 외부 서비스에 연결한다. 이때 쓰는 MCP는 Claude가 외부 도구와 데이터에 접근하는 방식을 정한 프로토콜이다. 같은 영업 업무라도 어떤 서비스를 연결할지와 그 자료로 무엇을 할지는 서로 다른 파일에서 정한다.

| 플러그인 내부 경로 | 담당하는 내용 | 이용 시점 |
|---|---|---|
| `.claude-plugin/plugin.json` | 개별 플러그인을 설명하는 매니페스트 | 플러그인을 구성할 때 |
| `.mcp.json` | MCP를 통한 외부 서비스 연결 설정 | 팀에서 쓰는 도구에 연결할 때 |
| `commands/` | 사용자가 이름으로 호출하는 작업 | 세션에서 특정 작업을 직접 시작할 때 |
| `skills/` | 직무 지식, 권장 방식, 단계별 절차 | Claude가 관련 요청을 처리할 때 |

README는 일부 작업을 나눠 맡는 서브에이전트도 플러그인에 묶을 수 있다고 설명한다. 위 표는 README의 공통 디렉터리 예시에 나온 경로다. 팀은 Markdown과 JSON 파일을 편집해 플러그인 구성을 바꿀 수 있으며 별도 빌드 단계는 없다.

## 직무별 플러그인 선택

같은 서비스를 연결하더라도 업무에 따라 선택할 플러그인이 달라진다. 예를 들어 재무와 데이터 플러그인은 모두 BigQuery를 연결할 수 있다. 장부의 계정을 대사하는 일은 재무 플러그인이, SQL을 작성하고 분석 결과를 시각화하는 일은 데이터 플러그인이 다룬다.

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

개인 업무가 매일 반복될 때는 `productivity`에 일정과 할 일을 맡길 수 있다. 반면 팀원이 어느 서비스에 자료를 남겼는지 알기 어려울 때는 `enterprise-search`로 여러 서비스에 걸쳐 찾는다. 필요한 직무가 목록에 없으면 마지막 항목인 `cowork-plugin-management`로 새 플러그인을 만들 수 있다.

## 설치와 첫 실행

Cowork에서는 웹 카탈로그에서 필요한 플러그인을 골라 설치한다. Claude Code에서는 플러그인이 들어 있는 마켓플레이스를 먼저 등록한다. 다음 두 줄은 Anthropic의 마켓플레이스를 등록하고 그 안에서 영업 플러그인을 설치하는 README의 예시다. [Cowork 플러그인 카탈로그](https://claude.com/plugins/)

```bash
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install sales@knowledge-work-plugins
```

설치하면 관련 요청에서 스킬이 자동으로 작동하고 세션에서 해당 플러그인의 슬래시 커맨드를 쓸 수 있다. 아래 예시에서 콜론 앞은 플러그인 이름이고 뒤는 실행할 작업 이름이다. 각 커맨드는 해당 플러그인을 설치한 세션에서 쓴다.

| 실행하려는 작업 | 슬래시 커맨드 |
|---|---|
| 고객과의 통화 준비 | `/sales:call-prep` |
| 계정 대사 | `/finance:reconciliation` |
| 데이터 질의 작성 | `/data:write-query` |
| 제품 명세 작성 | `/product-management:write-spec` |

## 팀의 업무 방식 반영

영업팀이 CRM을 바꾸는 경우와 통화 준비 절차를 바꾸는 경우는 수정할 위치가 다르다. 전자는 데이터 연결 문제이므로 `.mcp.json`에서 연결 대상을 바꾼다. 후자는 스킬 파일에서 통화 전에 확인할 항목과 진행 순서를 고친다.

| 바꾸려는 내용 | 수정 방법 |
|---|---|
| 팀이 쓰는 업무 서비스 | `.mcp.json`에서 실제 사용하는 서비스의 연결 설정을 지정한다. |
| 사내 용어와 조직 구조 | 스킬 파일에 용어의 뜻과 각 조직이 맡은 일을 적는다. |
| 표준 업무 절차 | 팀이 실제 업무를 처리하는 순서에 맞춰 스킬 내용을 고친다. |
| 새로운 직무 지원 | 기존 디렉터리 구조를 따르거나 플러그인 관리용 플러그인을 이용해 새로 작성한다. |

팀은 수정한 플러그인을 공유해 같은 용어와 절차를 여러 요청에 재사용할 수 있다. 예를 들어 고객 문의를 처리할 때마다 상위 지원팀에 전달할 내용을 다시 설명하는 대신, 전달 절차를 고객 지원 스킬에 기록해 두는 방식이다.

## 배포 범위와 한계

저장소의 `.claude-plugin/marketplace.json`은 Anthropic이 직접 만든 플러그인을 열거한다. Claude 전체 플러그인은 별도 디렉터리에서 찾을 수 있다. Anthropic은 이 저장소의 pull request를 적극적으로 관리하지 않으며 외부 제작자에게는 별도 제출 경로를 안내한다. [전체 디렉터리](https://claude.ai/plugins) / [플러그인 제출](https://claude.ai/directory/manage)

README는 각 플러그인으로 어떤 업무를 시작할 수 있는지와 어떤 서비스를 연결할 수 있는지 설명한다. 업무별 정확도, 절약한 시간, 조직별 적용 결과를 측정한 벤치마크는 제시하지 않는다.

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
