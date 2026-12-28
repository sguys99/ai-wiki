---
title: "How Claude Code works"
type: article
year: 2026
category: agents
raw_path: raw/articles/anthropic-2026-how-claude-code-works.md
raw_filename: "anthropic-2026-how-claude-code-works.md"
source_collection: external
author: "Anthropic"
url: "https://code.claude.com/docs/en/how-claude-code-works#the-agentic-loop"
publisher: "Claude Code Docs"
tags: [claude-code, agents, agent-loop, tool-use, harness, context-window, compaction, permissions]
figures:
  - id: fig01
    file: assets/anthropic-2026-how-claude-code-works/page-full.png
    raw: raw/articles/anthropic-2026-how-claude-code-works-figures/page-full.png
    caption: "문서 상단부터 세션 설명까지 담은 화면으로 쿠키 배너가 루프 일부를 가린다"
    strategy: screenshot
    curated: false
  - id: fig02
    file: assets/anthropic-2026-how-claude-code-works/crop01.png
    raw: raw/articles/anthropic-2026-how-claude-code-works-figures/crop01.png
    caption: "자동 캡처에서 질문 입력란과 쿠키 배너가 사용자 개입 경로와 종료 지점을 가린다"
    strategy: crop
    curated: false
  - id: fig03
    file: assets/anthropic-2026-how-claude-code-works/crop02.png
    raw: raw/articles/anthropic-2026-how-claude-code-works-figures/crop02.png
    caption: "같은 대화를 이어 가는 경우와 새 세션 ID를 만드는 경우를 비교한 화면 캡처"
    strategy: crop
    curated: false
  - id: fig04
    file: assets/anthropic-2026-how-claude-code-works/fig04.svg
    raw: raw/articles/anthropic-2026-how-claude-code-works-figures/fig04.svg
    caption: "검증 결과에 따라 작업을 마치거나 정보를 더 모은다. 사용자는 어느 단계에서든 방향을 바꿀 수 있다"
    strategy: fetched
    curated: true
  - id: fig05
    file: assets/anthropic-2026-how-claude-code-works/fig05.svg
    raw: raw/articles/anthropic-2026-how-claude-code-works-figures/fig05.svg
    caption: "어두운 배경에서 검증 후 다시 정보를 수집하는 경로와 사용자 개입 위치를 보여 준다"
    strategy: fetched
    curated: false
  - id: fig06
    file: assets/anthropic-2026-how-claude-code-works/fig06.svg
    raw: raw/articles/anthropic-2026-how-claude-code-works-figures/fig06.svg
    caption: "세션을 재개하면 같은 ID에 기록이 이어지고 대화를 분기하면 새 ID에 기록이 쌓인다"
    strategy: fetched
    curated: true
  - id: fig07
    file: assets/anthropic-2026-how-claude-code-works/fig07.svg
    raw: raw/articles/anthropic-2026-how-claude-code-works-figures/fig07.svg
    caption: "어두운 배경에서 기존 대화의 연장과 새 세션의 시작점을 비교한다"
    strategy: fetched
    curated: false
---

## 한 줄 요약 (One-line Summary)

Claude Code에서 모델은 도구의 실행 결과를 읽고 다음 작업을 고른다. 같은 테스트 실행도 처음에는 실패 원인을 찾는 데, 코드 수정 뒤에는 문제가 해결됐는지 검증하는 데 쓰인다.

## 1. 자료 정보 (Document Information)

- Anthropic의 Claude Code 공식 문서 [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works#the-agentic-loop) 전문을 수집했다. 지정한 시작 절은 「The agentic loop」다.
- 문서에 발행일이 없어 수집일인 2026년 12월 28일을 기준으로 연도를 기록했다.
- 작업의 진행 방식과 실행 환경, 세션 관리, 권한을 다룬다. 권한 모드의 기본값은 버전과 접속 방식에 따라 달라진다.

## 2. 주요 기여 (Key Contributions)

- agent loop는 모델이 도구를 선택하고 그 결과를 다음 판단에 반영하는 과정이다. 정보 수집, 실행, 검증이 서로 겹치며 코드에 대한 질문은 정보 수집만으로도 답할 수 있다.
- harness는 모델이 쓸 도구를 제공하고 모델에 전달할 컨텍스트를 관리하는 실행 환경이다. Claude Code가 이 역할을 맡는다.
- 사용자는 작업 도중에 방향을 바꿀 수 있다. 권한 설정으로 실행 범위를 정하고 체크포인트로 일부 파일 변경을 복원할 수도 있다.

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

### 테스트 실패에서 다음 작업까지

「The agentic loop」의 「Models」와 「Tools」는 판단과 실행을 구분한다. 사용자가 실패한 테스트를 고쳐 달라고 요청하면 Claude 모델이 먼저 테스트 실행을 선택할 수 있다. 실행 도구가 테스트를 수행하고 오류 출력을 반환한다. 모델은 오류 출력을 읽고 관련 소스 파일을 검색한다.

| 순서 | 수행하는 일 | 다음 판단의 근거 |
|---|---|---|
| 1 | 테스트 모음을 실행한다 | 실패한 테스트 |
| 2 | 오류 출력을 읽는다 | 실패 지점과 원인을 좁힐 단서 |
| 3 | 관련 소스를 검색한다 | 읽을 파일의 위치 |
| 4 | 파일을 읽는다 | 실패와 관련된 코드의 동작 |
| 5 | 해당 파일을 편집한다 | 다시 검사할 변경 사항 |
| 6 | 테스트를 다시 실행한다 | 수정 후에도 문제가 남았는지 여부 |

검증에서 다시 실패하면 그 오류가 다음 조사에 쓰인다. 이 예시는 버그 수정의 한 경로다. 리팩터링은 검증에 많은 작업이 필요할 수 있으며 사용자는 어느 단계에서든 새로운 단서를 줄 수 있다.

### 기본 도구와 확장

「Tools」는 기본 기능을 파일 조작, 검색, 명령 실행, 웹, 코드 분석으로 분류한다. 타입 오류와 경고를 확인하거나 정의와 참조를 찾는 코드 분석에는 플러그인이 필요하다. Claude는 사용자에게 질문하거나 서브에이전트에 일을 맡길 수도 있다.

| 확장 | 역할과 컨텍스트 비용 |
|---|---|
| 스킬 | 작업 절차를 제공한다. 기본적으로 시작할 때 설명만 읽고 사용할 때 본문을 읽는다 |
| MCP | 모델이 외부 도구와 서비스에 접근하는 방식을 정한 표준이다. 기본적으로 도구 이름과 서버 지침을 먼저 읽고 상세 정의는 필요할 때 불러온다 |
| 훅 | 특정 이벤트에 맞춰 지정한 작업을 자동으로 실행한다 |
| 서브에이전트 | 별도 컨텍스트에서 작업하고 요약을 반환한다. 새로 시작하거나 기존 대화를 복사해서 시작한다 |

### 실행 장소와 세션

「What Claude can access」와 「Environments and interfaces」는 프로젝트 파일, 터미널, Git 상태와 설정한 확장을 접근 대상으로 든다. 디렉터리 밖의 파일 접근은 권한 모드에 따라 달라진다. 로컬과 Remote Control에서는 사용자 컴퓨터, 클라우드에서는 Anthropic이나 조직이 운영하는 환경, SSH에서는 접속한 원격 컴퓨터에서 명령을 실행한다.

「Work with sessions」에 따르면 로컬 대화의 메시지와 도구 실행 내역, 결과는 `~/.claude/projects/` 아래 평문 JSONL 파일에 기록한다. 현재 디렉터리에서 Git 브랜치를 바꾸면 파일이 바뀌고 대화는 유지된다. worktree는 같은 저장소의 브랜치를 별도 디렉터리에서 작업할 수 있게 한다.

- `claude --continue`와 `claude --resume`은 같은 세션 ID로 대화를 잇는다.
- `--fork-session`이나 `/branch`는 대화 이력을 새 세션 ID로 복사한다.
- 새 세션은 이전 대화 없이 시작한다. 프로젝트의 지시 파일(instruction file)인 `CLAUDE.md`와 자동 메모리로 세션 사이에 정보를 유지할 수 있다. 기존 `AGENTS.md`를 대신 읽도록 할 수도 있다.

### 컨텍스트의 한도와 보존

context window는 모델이 한 번에 받아들일 수 있는 토큰 수의 한도다. 「The context window」에 따르면 대화와 파일 내용, 명령 출력 외에 시스템 지침도 이 공간을 쓴다. 자동 메모리를 켜면 세션 시작 시 `MEMORY.md`의 앞 200줄과 25KB 중 먼저 도달하는 한도까지 읽는다.

compaction은 길어진 대화를 요약해 작업을 이어 가는 처리다. 요약은 사용자 요청과 주요 코드를 유지하지만 초반의 세부 지시를 놓칠 수 있다. `/context`로 사용량을 확인하고 `/compact`에 초점을 지정하거나 `CLAUDE.md`의 `Compact Instructions` 절에 보존 기준을 쓴다.

### 권한과 작업 중 개입

「Control what Claude can do」에서 Auto는 분류기가 대부분의 작업을 검토하고 위험하다고 판단한 작업을 차단한다. 대화형 터미널과 VS Code에서는 v2.1.283부터 기본 시작 모드다. 이전 버전에서는 Pro, Max, Ultra, Team 요금제에만 기본으로 적용된다.

| 모드 | 승인 범위 |
|---|---|
| Manual | 파일 편집과 셸 명령 전에 묻는다 |
| Accept edits | 편집과 `mkdir` 같은 일반 파일 시스템 명령을 허용한다. 클라우드 세션 밖에서 그 밖의 명령을 실행할 때는 읽기 전용인 경우를 제외하고 승인을 요청한다 |
| Plan | 작업에 착수하기 전에 조사하고 계획을 제안한다 |

`.claude/settings.json`에서 신뢰하는 명령을 개별 허용할 수 있다. 「Interrupt and steer」에서는 Esc 한 번으로 진행 중인 실행을 취소하거나 Enter로 정정 메시지를 대기열에 등록한다. 실행 중인 도구가 끝나면 같은 차례 안에서 정정 내용을 읽고 다음 단계를 조정한다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

공식 사용 안내서로 성공률이나 속도 비교 수치는 없다. 「Work effectively with Claude Code」는 로그인 오류를 조사하다 세션 처리가 문제라고 알려 주는 예와 만료된 카드의 결제 오류를 `src/payments/`에서 조사하도록 맡기는 예를 든다. 두 경우 모두 사용자가 조사 범위를 좁히고 모델이 세부 절차를 고른다.

## 5. 한계와 향후 과제 (Limitations and Future Work)

- 「When context fills up」에서 큰 파일이나 출력 하나가 요약 직후에도 공간을 채우면 몇 차례 시도한 뒤 자동 요약을 중단하고 오류를 표시한다.
- 「Undo changes with checkpoints」에서 체크포인트는 Claude가 편집한 파일의 사본이다. Git과 별도로 유지하며 세션을 재개해도 쓸 수 있다. 복원 시 심볼릭 링크와 하드 링크 파일을 건너뛰고 원격 데이터베이스, API, 배포 변경은 되돌릴 수 없다.

## 6. 관련 연구 (Related Work)

- [[agents/runkle-2026-the-art-of-loop-engineering|The Art of Loop Engineering]]은 모델과 도구 사이의 반복과 결과를 별도로 채점하는 반복을 구분한다.
- [[agents/anthropic-2025-effective-context-engineering-for-ai|Effective Context Engineering for AI Agents]]는 대화 요약과 서브에이전트가 긴 작업에서 컨텍스트를 절약하는 원리를 설명한다.
- [[agents/anthropic-2025-equipping-agents-for-the-real|Agent Skills]]는 스킬의 설명과 본문을 다른 시점에 읽는 구조를 다룬다.

## 7. 용어집 (Glossary)

| 용어 | 뜻 |
|---|---|
| Auto memory | Claude가 작업하면서 파악한 선호 등을 세션 사이에 보존하는 기능 |
| Compact Instructions | 요약할 때 유지할 내용을 지정하는 `CLAUDE.md`의 절 |
| Remote Control | 로컬에서 실행하는 Claude Code를 브라우저에서 조작하는 방식 |
| `/branch` | 현재 대화를 복사해 별도 세션을 여는 커맨드 |
| 체크포인트 | Claude가 편집한 파일을 이전 상태로 복원하기 위해 저장한 사본 |

## 8. 그림 후보 (Figure Candidates)

| id | page | caption | strategy | 추천 |
|---|---|---|---|---|
| fig01 | 웹 | 문서 상단부터 세션 설명까지 담은 화면으로 쿠키 배너가 루프 일부를 가린다 | screenshot | 상단 기록용 |
| fig02 | 웹 | 자동 캡처에서 질문 입력란과 쿠키 배너가 사용자 개입 경로와 종료 지점을 가린다 | crop | 일부 가림 |
| fig03 | 웹 | 같은 대화를 이어 가는 경우와 새 세션 ID를 만드는 경우를 비교한 화면 캡처 | crop | 원본과 중복 |
| fig04 | 웹 | 검증 결과에 따라 작업을 마치거나 정보를 더 모은다. 사용자는 어느 단계에서든 방향을 바꿀 수 있다 | fetched | ★ 위키 권장 |
| fig05 | 웹 | 어두운 배경에서 검증 후 다시 정보를 수집하는 경로와 사용자 개입 위치를 보여 준다 | fetched | 어두운 배경 사본 |
| fig06 | 웹 | 세션을 재개하면 같은 ID에 기록이 이어지고 대화를 분기하면 새 ID에 기록이 쌓인다 | fetched | ★ 위키 권장 |
| fig07 | 웹 | 어두운 배경에서 기존 대화의 연장과 새 세션의 시작점을 비교한다 | fetched | 어두운 배경 사본 |
