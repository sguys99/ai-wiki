---
title: "Knowledge Work Plugins"
type: repo
year: 2026
category: applications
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

## 한 줄 요약 (One-line Summary)

Anthropic은 Claude Cowork와 Claude Code에서 쓸 수 있는 직무별 플러그인 11종을 공개했다. 각 팀은 필요한 플러그인을 설치하고 파일을 편집해 업무 절차와 연결 서비스를 바꿀 수 있다.

## 1. 자료 정보 (Document Information)

2026년에 공개한 저장소의 루트 README다. Anthropic이 만든 플러그인 목록과 설치 예시, 디렉터리 구조, 조직별 수정 방법을 설명한다. 라이선스는 Apache-2.0이다.

## 2. 주요 기여 (Key Contributions)

| 업무 범위 | 플러그인 | 대표 용도 |
|---|---|---|
| 개인 및 조직 내 업무 | `productivity`, `enterprise-search` | 일정과 할 일 관리, 여러 사내 서비스에 걸친 검색 |
| 고객 접점 | `sales`, `customer-support`, `marketing` | 통화 준비, 문의 분류와 답변 초안, 캠페인 기획 |
| 제품 개발 | `product-management` | 제품 명세 작성, 로드맵 기획, 사용자 조사 종합 |
| 전문 실무 | `legal`, `finance`, `data`, `bio-research` | 계약 검토, 계정 대사, 데이터 분석, 전임상 연구 자료 탐색 |
| 플러그인 관리 | `cowork-plugin-management` | 조직의 업무에 맞춰 플러그인 생성 및 수정 |

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

스킬은 Claude가 요청에 맞춰 참고하는 전문 지식과 작업 절차다. 사용자가 특정 작업을 직접 시작할 때는 슬래시 커맨드을 쓴다. 커넥터는 외부 서비스와 Claude를 연결하며, 연결에는 도구와 데이터에 접근하는 표준 프로토콜인 MCP를 쓴다.

| 경로 | 역할 |
|---|---|
| `.claude-plugin/plugin.json` | 개별 플러그인의 매니페스트 |
| `.mcp.json` | 외부 서비스 연결 설정 |
| `skills/` | 관련 요청에서 자동으로 참조하는 절차와 지식 |
| `commands/` | 사용자가 직접 호출하는 명령 |

Cowork에서는 플러그인 카탈로그에서 설치한다. Claude Code에서는 마켓플레이스를 등록한 다음 `sales@knowledge-work-plugins`처럼 원하는 플러그인을 지정한다. 설치 후에는 `/sales:call-prep`으로 영업 통화를 준비할 수 있다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

README가 제시하는 결과물은 설치 가능한 플러그인 11종이다. 직무별 활용 예시와 커넥터 목록을 제공하며, 작업 정확도나 소요 시간에 대한 벤치마크 수치는 제시하지 않는다.

## 5. 한계와 향후 과제 (Limitations and Future Work)

기본 스킬은 여러 조직에 공통인 업무를 다룬다. 팀의 용어, 조직 구조, 절차는 스킬 파일에 기록하고 실제 사용하는 서비스는 `.mcp.json`에서 지정한다. 외부 제작자가 자기 플러그인을 공개할 때는 Anthropic이 안내한 디렉터리 제출 페이지를 이용한다.

## 6. 관련 연구 (Related Work)

- [[agents/agentskills-agentskills|Agent Skills 규격]]은 개별 스킬의 구성과 로딩 방식을 설명한다.

## 7. 용어집 (Glossary)

| 용어 | 이 자료에서의 의미 |
|---|---|
| 직무별 플러그인 | 한 직무에 필요한 스킬, 명령, 서비스 연결 등을 묶은 배포 단위 |
| 슬래시 커맨드 | 사용자가 이름으로 작업을 시작하는 세션 명령 |
| 커넥터 | 업무 서비스에 접근할 수 있게 하는 MCP 연결 |
| 마켓플레이스 | Claude Code에서 설치할 플러그인을 찾도록 등록하는 목록 |
