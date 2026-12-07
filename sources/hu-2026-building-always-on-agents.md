---
title: "Building always-on agents"
type: article
year: 2026
category: agents
raw_path: /Users/kmyu/Desktop/project/ai-wiki/raw/articles/hu-2026-building-always-on-agents.md
raw_filename: "hu-2026-building-always-on-agents.md"
source_collection: external
author: "William Hu"
publisher: "Claude"
publication_date: "2026-11-13"
url: "https://claude.com/ko/resources/articles/building-always-on-agents"
tags: [agents, event-driven, agent-memory, permissions, claude-managed-agents]
figures:
  - id: fig01
    label: Image 1
    kind: figure
    file: assets/hu-2026-building-always-on-agents/fig01.gif
    raw: raw/articles/hu-2026-building-always-on-agents-figures/fig01.gif
    caption: "이벤트가 도착하면 에이전트가 짧게 실행되어 상태를 저장한다. 다음 이벤트까지 대기하는 동안에는 모델 토큰을 쓰지 않는다."
    strategy: fetched
    curated: true
  - id: fig02
    label: Image 2
    kind: figure
    file: assets/hu-2026-building-always-on-agents/fig02.png
    raw: raw/articles/hu-2026-building-always-on-agents-figures/fig02.png
    caption: "수신함에 기록된 이벤트를 작업자가 읽는다. 같은 ID로 재전송된 행은 제외하고 실행을 마친 뒤 처리 상태를 갱신한다."
    strategy: fetched
    curated: true
  - id: fig03
    label: Image 3
    kind: figure
    file: assets/hu-2026-building-always-on-agents/fig03.png
    raw: raw/articles/hu-2026-building-always-on-agents-figures/fig03.png
    caption: "답장 확인 시각과 뉴스레터 발행 일정은 타이머 표에 남는다. 스케줄러는 기한이 된 항목을 수신함 이벤트로 바꾼다."
    strategy: fetched
    curated: true
  - id: fig04
    label: Image 4
    kind: figure
    file: assets/hu-2026-building-always-on-agents/fig04.png
    raw: raw/articles/hu-2026-building-always-on-agents-figures/fig04.png
    caption: "매번 읽는 사용자 지시, 파일 목록, 보고 기록과 필요할 때 여는 사용자 노트 및 작업별 진행 파일을 구분한다."
    strategy: fetched
    curated: true
  - id: fig05
    label: Image 5
    kind: figure
    file: assets/hu-2026-building-always-on-agents/fig05.gif
    raw: raw/articles/hu-2026-building-always-on-agents-figures/fig05.gif
    caption: "기존 세션의 대화 기록이 길어지다가 요약 시점에 컨텍스트 점유량이 줄어든다. 새 세션도 공통 입력을 읽는다."
    strategy: fetched
    curated: true
  - id: fig06
    label: Image 6
    kind: figure
    file: assets/hu-2026-building-always-on-agents/fig06.png
    raw: raw/articles/hu-2026-building-always-on-agents-figures/fig06.png
    caption: "실행이 끝날 때 알림을 생략하거나 메시지를 발송하거나 사용자에게 결정을 요청한다. 승인 요청은 별도 화면에도 표시할 수 있다."
    strategy: fetched
    curated: true
  - id: fig07
    label: Image 7
    kind: figure
    file: assets/hu-2026-building-always-on-agents/fig07.gif
    raw: raw/articles/hu-2026-building-always-on-agents-figures/fig07.gif
    caption: "직접 구축한 시스템에서는 타이머 만료와 사용자 답변이 모두 수신함을 거쳐 다음 실행으로 이어진다."
    strategy: fetched
    curated: true
  - id: fig08
    label: Image 8
    kind: figure
    file: assets/hu-2026-building-always-on-agents/fig08.gif
    raw: raw/articles/hu-2026-building-always-on-agents-figures/fig08.gif
    caption: "Claude Managed Agents의 예약 배포는 세션을 직접 시작한다. 주황색 테두리는 제품 개발자가 맡는 구성 요소다."
    strategy: fetched
    curated: true
---

## 한 줄 요약 (One-line Summary)

상시 에이전트는 이벤트가 도착할 때만 일한다. 수신함과 타이머가 실행 시점을 정하고, 메모리와 권한 설정이 작업의 연속성과 범위를 정하며, 발신함이 사용자에게 전달할 결과를 보관한다.

## 1. 자료 정보 (Document Information)

William Hu가 2026년 11월 13일 Claude에 발표한 설계 해설이다. 기존 에이전트에 먼저 행동하는 기능을 추가하거나 새 제품을 만드는 개발자를 대상으로 한다.

## 2. 주요 기여 (Key Contributions)

- 실행 한 번을 뜻하는 run과 메시지 및 도구 실행 기록이 남는 세션을 구분한다. 하나의 세션을 여러 run에 걸쳐 이어갈 수 있다.
- 이벤트 수신부터 사용자 알림까지 다섯 구성 요소의 책임을 나누고, 중복 수신이나 작업자 중단에 대응하는 방법을 설명한다.
- 직접 구축하는 경우와 Claude Managed Agents를 사용하는 경우를 비교해 개발자가 구현할 부분을 도식에 표시한다.

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

| 구성 요소 | 설계와 동작 |
|---|---|
| 이벤트 수신함 | HTTP 핸들러가 이벤트를 영구 저장한 뒤 신속히 응답한다. 원천의 고유 ID로 중복을 거르고, 수신함당 작업자 하나가 대기 중인 항목을 묶어 실행한다. 완료 여부는 실행 후 기록한다. |
| 타이머 | 에이전트가 정한 일회성 후속 확인과 사용자가 정한 반복 일정을 별도 표에 둔다. 기한이 되면 스케줄러가 일회성 항목을 완료 처리하거나 반복 일정의 다음 시각을 정한 뒤 수신함에 이벤트를 추가한다. |
| 메모리 | 실행마다 사용자 지시와 노트 인덱스, 이미 보고한 내용을 읽는다. 사용자 노트와 작업별 진행 기록은 필요할 때 연다. 이슈 추적기 등에서 다시 조회할 수 있는 자료에는 참조만 남긴다. |
| 권한 | 자격 증명은 실행 환경 밖의 프록시가 요청에 추가한다. 위험도가 높은 작업은 분류기로 검토하고, 사용자 판단이 필요하면 호출 도중 세션을 저장한다. 답변이 수신함에 도착하면 다음 실행이 재개한다. |
| 발신함 | 알릴 일이 있으면 전송하고, 없으면 조용히 종료한다. 전달 속도 조절이나 오류 복구가 필요하면 대기 메시지를 표에 보관하고 발송 서비스가 읽게 한다. 승인 요청은 별도 화면에도 표시할 수 있다. |

기존 세션은 지금까지의 메시지와 도구 실행 기록을 복원한다. compaction은 오래된 대화 이력을 요약해 컨텍스트 공간을 확보하는 처리다. 새 세션을 시작하거나 대화를 요약할 때 필요한 세부 사항을 잃을 수 있으므로 장기간 유지할 정보는 실행 도중 메모리에 쓴다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

저자는 모델이 사용자의 의도와 확인이 필요한 시점을 더 잘 판단하게 된 점을 상시 에이전트에 관심이 높아진 배경으로 꼽는다.

저자는 모델 비용 변화를 도입 배경으로 제시한다. Opus 5 대비 Opus 5.5의 해결 과제당 비용은 장시간 코딩 벤치마크 한 건에서 78% 낮았고, 일반 작업에서 제시한 감소율은 40%였다. 다섯 구성 요소를 적용한 시스템의 운영 비용이나 알림 품질은 별도로 측정하지 않았다.

## 5. 한계와 향후 과제 (Limitations and Future Work)

사용자별 수신함 하나에서 시작하면 같은 사용자의 작업 간 충돌을 줄일 수 있다. 동시에 처리할 일이 많다면 수신함을 더 나눌 수 있다. 알림 빈도는 제품별 평가가 필요하다. 너무 자주 보내면 중요한 소식이 묻히고, 지나치게 줄이면 사용자가 알아야 할 변화를 놓친다.

## 6. 관련 연구 (Related Work)

- [[agents/runkle-2026-the-art-of-loop-engineering|이벤트에서 시작하는 에이전트 루프]]는 외부 시스템의 갱신이 다음 실행으로 이어지는 구조를 설명한다.
- [[agents/osmani-2026-loop-engineering|반복 실행을 위한 자동화와 상태 저장]]은 실행 사이에 파일로 작업 상태를 넘기는 사례를 다룬다.

## 7. 용어집 (Glossary)

| 용어 | 이 글에서의 뜻 |
|---|---|
| run | 이벤트를 받아 일하고 상태를 기록할 때까지의 한 차례 실행 |
| session | 실행을 이어갈 수 있도록 메시지와 도구 실행 내역을 보관하는 단위 |
| follow-up | 에이전트가 스스로 정한 다음 확인 시점 |
| deferred tool call | 추가 정보나 승인을 받을 때까지 보류한 개별 도구 작업 |
| dreaming | 여러 세션을 다시 읽어 오래된 메모리를 갱신하고 반복되는 패턴을 찾는 과정 |

## 8. 그림 후보 (Figure Candidates)

| id | page | caption | strategy | 추천 |
|---|---|---|---|---|
| fig01 | 웹 | 이벤트가 도착하면 에이전트가 짧게 실행되어 상태를 저장한다. 다음 이벤트까지 대기하는 동안에는 모델 토큰을 쓰지 않는다. | fetched | ★ 위키 수록 |
| fig02 | 웹 | 수신함에 기록된 이벤트를 작업자가 읽는다. 같은 ID로 재전송된 행은 제외하고 실행을 마친 뒤 처리 상태를 갱신한다. | fetched | ★ 위키 수록 |
| fig03 | 웹 | 답장 확인 시각과 뉴스레터 발행 일정은 타이머 표에 남는다. 스케줄러는 기한이 된 항목을 수신함 이벤트로 바꾼다. | fetched | ★ 위키 수록 |
| fig04 | 웹 | 매번 읽는 사용자 지시, 파일 목록, 보고 기록과 필요할 때 여는 사용자 노트 및 작업별 진행 파일을 구분한다. | fetched | ★ 위키 수록 |
| fig05 | 웹 | 기존 세션의 대화 기록이 길어지다가 요약 시점에 컨텍스트 점유량이 줄어든다. 새 세션도 공통 입력을 읽는다. | fetched | ★ 위키 수록 |
| fig06 | 웹 | 실행이 끝날 때 알림을 생략하거나 메시지를 발송하거나 사용자에게 결정을 요청한다. 승인 요청은 별도 화면에도 표시할 수 있다. | fetched | ★ 위키 수록 |
| fig07 | 웹 | 직접 구축한 시스템에서는 타이머 만료와 사용자 답변이 모두 수신함을 거쳐 다음 실행으로 이어진다. | fetched | ★ 위키 수록 |
| fig08 | 웹 | Claude Managed Agents의 예약 배포는 세션을 직접 시작한다. 주황색 테두리는 제품 개발자가 맡는 구성 요소다. | fetched | ★ 위키 수록 |
