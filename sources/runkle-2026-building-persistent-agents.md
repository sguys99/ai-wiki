---
title: "Building Persistent Agents"
type: article
year: 2026
category: agents
raw_path: raw/articles/runkle-2026-building-persistent-agents.md
raw_filename: "runkle-2026-building-persistent-agents.md"
source_collection: external
author: "Sydney Runkle, Victor Moreira, Harrison Chase, Nathan Drezner"
publisher: "LangChain Blog"
url: "https://www.langchain.com/blog/building-persistent-agents"
publication_date: "2026-12-08"
tags: [agents, langchain, deep-agents, langsmith, persistent-agents, memory, durable-execution, observability, governance]
figures:
  - id: fig01
    label: Figure 1
    kind: figure
    file: assets/runkle-2026-building-persistent-agents/fig01.png
    raw: raw/articles/runkle-2026-building-persistent-agents-figures/fig01.png
    caption: "LLM의 텍스트 생성에서 외부 도구 실행, 추론 모델, 코딩 에이전트를 거쳐 장기 목표를 맡는 단계까지의 변화"
    strategy: fetched
    curated: true
  - id: fig02
    label: Figure 2
    kind: figure
    file: assets/runkle-2026-building-persistent-agents/fig02.png
    raw: raw/articles/runkle-2026-building-persistent-agents-figures/fig02.png
    caption: "글 한 편은 작성하면 끝나지만 연간 독자 증가 목표에는 주제 선정, 집필, 독자 응대가 반복된다."
    strategy: fetched
    curated: true
  - id: fig03
    label: Figure 3
    kind: figure
    file: assets/runkle-2026-building-persistent-agents/fig03.png
    raw: raw/articles/runkle-2026-building-persistent-agents-figures/fig03.png
    caption: "Actively는 고객사별로 나뉘던 피드백을 영업 업무별로 모아 여러 고객사에 적용한다."
    strategy: fetched
    curated: true
  - id: fig04
    label: Figure 4
    kind: figure
    file: assets/runkle-2026-building-persistent-agents/fig04.png
    raw: raw/articles/runkle-2026-building-persistent-agents-figures/fig04.png
    caption: "외부 이벤트, 개발자가 등록한 일정, 에이전트가 정한 후속 일정이 각각 실행을 시작한다."
    strategy: fetched
    curated: true
  - id: fig05
    label: Figure 5
    kind: figure
    file: assets/runkle-2026-building-persistent-agents/fig05.png
    raw: raw/articles/runkle-2026-building-persistent-agents-figures/fig05.png
    caption: "초기 지식으로 채운 메모리를 피드백, 뒤늦게 확인한 결과, 새로 발견한 사실로 갱신하는 과정"
    strategy: fetched
    curated: true
  - id: fig06
    label: Figure 6
    kind: figure
    file: assets/runkle-2026-building-persistent-agents/fig06.png
    raw: raw/articles/runkle-2026-building-persistent-agents-figures/fig06.png
    caption: "의사와 병원 운영 체계, 의료 장비의 역할을 Deep Agents, Agent Server, 실행 환경에 대응시킨 그림"
    strategy: fetched
    curated: true
  - id: fig07
    label: Figure 7
    kind: figure
    file: assets/runkle-2026-building-persistent-agents/fig07.png
    raw: raw/articles/runkle-2026-building-persistent-agents-figures/fig07.png
    caption: "Deep Agents가 요약, 파일, 비동기 작업, 사용자별 권한을 이용해 현재 작업에 필요한 컨텍스트를 구성한다."
    strategy: fetched
    curated: true
  - id: fig08
    label: Figure 8
    kind: figure
    file: assets/runkle-2026-building-persistent-agents/fig08.png
    raw: raw/articles/runkle-2026-building-persistent-agents-figures/fig08.png
    caption: "비동기 조사를 맡긴 에이전트는 새 메시지에 먼저 답하고 조사 결과가 돌아오면 사용자에게 전달한다."
    strategy: fetched
    curated: true
  - id: fig09
    label: Figure 9
    kind: figure
    file: assets/runkle-2026-building-persistent-agents/fig09.png
    raw: raw/articles/runkle-2026-building-persistent-agents-figures/fig09.png
    caption: "Agent Server에서 이벤트가 API와 대기열을 거쳐 실행되고 상태 저장과 업데이트 전송으로 이어지는 경로"
    strategy: fetched
    curated: true
  - id: fig10
    label: Figure 10
    kind: figure
    file: assets/runkle-2026-building-persistent-agents/fig10.png
    raw: raw/articles/runkle-2026-building-persistent-agents-figures/fig10.png
    caption: "실행 중 도착한 메시지를 거절하거나 대기시키거나 기존 실행을 중단, 되돌림, 조정하는 다섯 방식"
    strategy: fetched
    curated: true
  - id: fig11
    label: Figure 11
    kind: figure
    file: assets/runkle-2026-building-persistent-agents/fig11.png
    raw: raw/articles/runkle-2026-building-persistent-agents-figures/fig11.png
    caption: "작업자가 멈추면 다른 작업자가 체크포인트에서 재개하고 승인 대기 중에는 연산 자원을 반납한다."
    strategy: fetched
    curated: true
  - id: fig12
    label: Figure 12
    kind: figure
    file: assets/runkle-2026-building-persistent-agents/fig12.png
    raw: raw/articles/runkle-2026-building-persistent-agents-figures/fig12.png
    caption: "Managed Agents가 Agent Server와 Deep Agents에 메시지 채널, 메모리, 인증 연결, 샌드박스를 결합한 구조"
    strategy: fetched
    curated: true
  - id: fig13
    label: Figure 13
    kind: figure
    file: assets/runkle-2026-building-persistent-agents/fig13.png
    raw: raw/articles/runkle-2026-building-persistent-agents-figures/fig13.png
    caption: "에이전트 상태는 샌드박스 밖에 두고 외부 서비스로 보내는 요청에는 프록시가 자격 증명을 붙인다."
    strategy: fetched
    curated: true
  - id: fig14
    label: Figure 14
    kind: figure
    file: assets/runkle-2026-building-persistent-agents/fig14.png
    raw: raw/articles/runkle-2026-building-persistent-agents-figures/fig14.png
    caption: "운영 기록에 평가와 후속 결과를 연결하고 검증한 수정안을 다시 harness에 반영하는 과정"
    strategy: fetched
    curated: true
  - id: fig15
    label: Figure 15
    kind: figure
    file: assets/runkle-2026-building-persistent-agents/fig15.png
    raw: raw/articles/runkle-2026-building-persistent-agents-figures/fig15.png
    caption: "등록된 에이전트의 신원에 따라 모델, 도구, 네트워크 접근을 제한하고 호출 기록을 남기는 구조"
    strategy: fetched
    curated: true
  - id: fig16
    label: Figure 16
    kind: figure
    file: assets/runkle-2026-building-persistent-agents/fig16.png
    raw: raw/articles/runkle-2026-building-persistent-agents-figures/fig16.png
    caption: "사용자 요청은 요청자 자격으로, 팀 공용 백그라운드 작업은 에이전트의 서비스 계정으로 실행한다."
    strategy: fetched
    curated: true
---

## 한 줄 요약 (One-line Summary)

Persistent agent는 한 번의 실행이 끝나도 목표를 계속 맡는 에이전트다. LangChain은 다음 실행을 시작하는 조건, 지난 실행에서 배운 내용, 이번 요청자의 권한을 함께 관리하는 구조를 설명한다.

## 1. 자료 정보 (Document Information)

2026년 12월 8일 LangChain Blog에 실린 Sydney Runkle, Victor Moreira, Harrison Chase, Nathan Drezner의 기술 해설이다. LangChain의 영업 지원용 GTM Agent와 타사 사례를 들어 Deep Agents, LangSmith Agent Server, LangSmith Managed Agents의 역할을 설명한다.

## 2. 주요 기여 (Key Contributions)

| 특성 | 관찰할 수 있는 동작 |
|---|---|
| 장기 목표 | 독자 증가처럼 측정할 결과를 지정하면 에이전트가 다음 작업을 정한다. |
| 상시 가용성 | 외부 이벤트와 일정에 반응하고 스스로 후속 작업을 예약하며 작업 도중에도 연락을 받는다. |
| 실행 간 학습 | 담당자의 초안 수정과 나중에 도착한 고객 답장을 이후 초안에 반영한다. |
| 여러 사용자와 접점 | 한 대화에서 여러 팀원이 협업하고 Slack에서 시작한 일을 웹에서도 이어간다. |

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

- **설계.** Harness는 모델이 현재 판단에 쓸 자료와 도구를 구성하는 소프트웨어다. Deep Agents는 긴 대화를 요약하고 큰 출력은 파일에 보관한다. Agent Server는 실행 순서, 체크포인트 복구, 승인 대기와 스트리밍을 맡는다.
- **관찰.** Trace는 모델과 도구, 서브에이전트가 수행한 단계를 시간순으로 살필 수 있는 기록이다. 최종 답변뿐 아니라 진행 경로와 뒤늦게 확인된 성과도 평가한다. 운영 실패 사례는 배포 전 회귀 검사에 재사용한다.
- **통제.** 등록부에 에이전트와 소유자를 기록한다. 사용자를 대리할 때는 양쪽 권한의 교집합을 적용한다. 게이트웨이와 샌드박스가 모델 비용, 민감한 작업, 외부 통신을 제한한다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

Actively는 고객사별 담당 에이전트를 영업 업무별로 재편해 한 번의 교정을 여러 고객사에 적용했다. LangChain의 GTM Agent는 Slack에서 초안 한 건을 승인하고 웹에서 여러 건을 검토하도록 구성했다. 저자들은 LangSmith Engine이 분석을 도운 trace가 누적 1억 2천만 건을 넘었다고 보고한다. 연간 독자 50% 증가는 목표 설정 예시이며, 이 글에는 대조군과 비교한 성능 수치가 없다.

## 5. 한계와 향후 과제 (Limitations and Future Work)

목표 지표가 실제 의도와 어긋나면 에이전트가 잘못된 방향으로 성과를 낼 수 있다. 메모리에 오래되거나 모순된 내용이 남으면 코드가 같아도 행동이 달라진다. 저자들은 운영 중 평가와 메모리 정리를 병행하고 권한 제한은 프롬프트 외부에서 집행하도록 제안한다.

## 6. 관련 연구 (Related Work)

- [[agents/runkle-2026-the-art-of-loop-engineering|에이전트의 네 가지 실행 루프]]는 외부 이벤트로 작업을 시작하고 운영 결과를 다음 변경에 반영하는 방식을 설명한다.
- [[agents/langchain-2026-how-stripe-built-kai-on|Stripe의 Kai]]는 파일 시스템과 샌드박스를 Deep Agents에 결합한 사례다.

## 7. 용어집 (Glossary)

| 용어 | 자료에서의 의미 |
|---|---|
| motion | 여러 고객사를 대상으로 반복하는 한 종류의 영업 업무 |
| dreaming | 최근 기록을 읽고 다음 실행에 쓸 메모리를 정리하는 백그라운드 작업 |
| double texting | 같은 대화에서 실행 중 새 메시지가 들어올 때의 처리 문제 |
| durable execution | 진행 상태를 프로세스 밖에 저장해 중단 후 이어가는 실행 방식 |
| connection | 외부 서비스에 접근할 때 사용할 사용자 또는 에이전트 자격 증명의 연결 단위 |

## 8. 그림 후보 (Figure Candidates)

| id | page | caption | strategy | 추천 |
|---|---|---|---|---|
| fig01 | 웹 | LLM의 텍스트 생성에서 외부 도구 실행, 추론 모델, 코딩 에이전트를 거쳐 장기 목표를 맡는 단계까지의 변화 | fetched | ★ 본문 반영 |
| fig02 | 웹 | 글 한 편은 작성하면 끝나지만 연간 독자 증가 목표에는 주제 선정, 집필, 독자 응대가 반복된다. | fetched | ★ 본문 반영 |
| fig03 | 웹 | Actively는 고객사별로 나뉘던 피드백을 영업 업무별로 모아 여러 고객사에 적용한다. | fetched | ★ 본문 반영 |
| fig04 | 웹 | 외부 이벤트, 개발자가 등록한 일정, 에이전트가 정한 후속 일정이 각각 실행을 시작한다. | fetched | ★ 본문 반영 |
| fig05 | 웹 | 초기 지식으로 채운 메모리를 피드백, 뒤늦게 확인한 결과, 새로 발견한 사실로 갱신하는 과정 | fetched | ★ 본문 반영 |
| fig06 | 웹 | 의사와 병원 운영 체계, 의료 장비의 역할을 Deep Agents, Agent Server, 실행 환경에 대응시킨 그림 | fetched | ★ 본문 반영 |
| fig07 | 웹 | Deep Agents가 요약, 파일, 비동기 작업, 사용자별 권한을 이용해 현재 작업에 필요한 컨텍스트를 구성한다. | fetched | ★ 본문 반영 |
| fig08 | 웹 | 비동기 조사를 맡긴 에이전트는 새 메시지에 먼저 답하고 조사 결과가 돌아오면 사용자에게 전달한다. | fetched | ★ 본문 반영 |
| fig09 | 웹 | Agent Server에서 이벤트가 API와 대기열을 거쳐 실행되고 상태 저장과 업데이트 전송으로 이어지는 경로 | fetched | ★ 본문 반영 |
| fig10 | 웹 | 실행 중 도착한 메시지를 거절하거나 대기시키거나 기존 실행을 중단, 되돌림, 조정하는 다섯 방식 | fetched | ★ 본문 반영 |
| fig11 | 웹 | 작업자가 멈추면 다른 작업자가 체크포인트에서 재개하고 승인 대기 중에는 연산 자원을 반납한다. | fetched | ★ 본문 반영 |
| fig12 | 웹 | Managed Agents가 Agent Server와 Deep Agents에 메시지 채널, 메모리, 인증 연결, 샌드박스를 결합한 구조 | fetched | ★ 본문 반영 |
| fig13 | 웹 | 에이전트 상태는 샌드박스 밖에 두고 외부 서비스로 보내는 요청에는 프록시가 자격 증명을 붙인다. | fetched | ★ 본문 반영 |
| fig14 | 웹 | 운영 기록에 평가와 후속 결과를 연결하고 검증한 수정안을 다시 harness에 반영하는 과정 | fetched | ★ 본문 반영 |
| fig15 | 웹 | 등록된 에이전트의 신원에 따라 모델, 도구, 네트워크 접근을 제한하고 호출 기록을 남기는 구조 | fetched | ★ 본문 반영 |
| fig16 | 웹 | 사용자 요청은 요청자 자격으로, 팀 공용 백그라운드 작업은 에이전트의 서비스 계정으로 실행한다. | fetched | ★ 본문 반영 |
