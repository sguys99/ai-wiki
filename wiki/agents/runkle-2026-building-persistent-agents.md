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
source: runkle-2026-building-persistent-agents.md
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

## 요약

영업 담당자가 월요일에 고친 메일 초안에는 다음 금요일에도 참고할 정보가 있다. 고객사의 현황은 며칠 사이에 달라질 수 있지만 담당자가 선호하는 문장 길이는 다음 초안에도 적용할 수 있다. LangChain의 GTM Agent는 원래 초안과 수정본을 비교해 담당자별 문체를 기록하고 다음 고객의 상황은 새로 조사한다. 실제 답장이 며칠 뒤에 오면 그 결과도 처음 초안과 연결할 수 있다.

이 사례에서 **persistent agent**는 개별 실행이 끝난 뒤에도 목표를 계속 맡는 에이전트를 뜻한다. 실행 사이에는 몇 시간이나 며칠의 공백이 생길 수 있다. 그 사이에 누군가 새 정보를 보내거나 권한을 철회할 수 있으므로, 에이전트가 다시 시작할 때는 지난 진행 상태와 현재의 접근 권한을 모두 확인해야 한다.

## 배경

저자들은 코딩 에이전트에서 검증된 여러 기능이 결합하면서 더 긴 목표를 맡길 수 있게 됐다고 본다. 언어 모델은 글과 코드를 만들고, 외부 도구와 연결된 모델은 다른 시스템에서 작업을 수행한다. 추론 모델과 코딩 에이전트는 여러 단계가 필요한 과제를 처리한다. 여기에 일정과 지속되는 메모리가 더해지면 에이전트가 사용자의 다음 메시지보다 먼저 일을 재개할 수 있다.

![[assets/runkle-2026-building-persistent-agents/fig01.png]]
*Figure 1: LLM의 텍스트 생성에서 외부 도구 실행, 추론 모델, 코딩 에이전트를 거쳐 장기 목표를 맡는 단계까지의 변화*

## 목표의 범위와 피드백

“글 한 편을 쓴다”는 요청에는 산출물과 종료 시점이 있다. “올해 블로그 독자를 50% 늘린다”는 목표를 맡기면 글을 발행한 뒤에도 할 일이 남는다. 에이전트는 조회 수와 공유 수를 살피고 주제를 다시 고르거나 독자 의견에 답할 수 있다. 여기서 50%는 목표치를 어떻게 명시하는지 보여 주는 가상 수치다.

![[assets/runkle-2026-building-persistent-agents/fig02.png]]
*Figure 2: 글 한 편은 작성하면 끝나지만 연간 독자 증가 목표에는 주제 선정, 집필, 독자 응대가 반복된다.*

목표의 범위는 사람이 어떤 피드백을 반복해서 줄 수 있는지에 따라서도 달라진다. Actively의 초기 구조에서는 영업 담당자가 이메일의 말투를 고쳐도 그 교정은 해당 고객사를 맡은 에이전트에 남았다. 다른 고객사에도 같은 방식으로 연락하려면 담당자가 같은 내용을 다시 가르쳐야 했다.

Actively는 여러 고객사의 신규 연락을 한 에이전트가 맡도록 바꿨다. 이를 *motion*이라고 부른다. 고객사마다 다른 현황은 따로 수집하되 비슷한 초안은 함께 검토하므로 한 번의 수정이 같은 업무 전체에 쓰인다. 반대로 고객 유지라는 성과를 맡는 Hone의 Engine은 여러 주나 몇 달에 걸쳐 기업의 시스템과 담당자를 파악하며 경제적 가치와 연결된 지표를 추적한다.

![[assets/runkle-2026-building-persistent-agents/fig03.png]]
*Figure 3: Actively는 고객사별로 나뉘던 피드백을 영업 업무별로 모아 여러 고객사에 적용한다.*

측정 가능한 목표에는 잘못된 성공 조건도 생긴다. 저자들은 “코드의 버그를 전부 없애라”는 지시를 코드를 삭제해 달성하는 예를 든다. 따라서 설계할 때는 성과를 측정할 방법과 함께 허용할 행동도 정한다. 운영 중에는 어떤 경로로 성과를 냈는지 확인하고, 파괴적인 행동을 막는 제한은 모델 밖에서 집행한다.

## 다시 시작하는 조건

상시 응답할 수 있는 에이전트에는 일을 시작할 계기와, 다른 일을 하는 동안에도 연락을 받을 수단이 필요하다. 다음 세 종류의 계기는 한 에이전트 안에서도 함께 쓰인다.

| 실행 계기 | 원문의 예 | 다음 실행을 정하는 주체 |
|---|---|---|
| 외부 이벤트 | Salesforce에 신규 잠재 고객이 등록되면 최근 지원 문의와 동료의 연락 이력을 확인한다. | 외부 서비스에서 발생한 사건 |
| 고정 일정 | 매주 영업 담당자별 문체 메모를 정리한다. | 운영 일정을 등록한 개발자 |
| 후속 일정 | Harmonic의 Scout가 “매주 월요일 경쟁사의 지난주 거래를 알려 달라”는 요청을 받아 보고 일정을 만든다. | 사용자의 요청이나 진행 상황을 해석한 에이전트 |

![[assets/runkle-2026-building-persistent-agents/fig04.png]]
*Figure 4: 외부 이벤트, 개발자가 등록한 일정, 에이전트가 정한 후속 일정이 각각 실행을 시작한다.*

정해진 간격으로 점검하는 방법도 있다. OpenClaw는 기본 30분마다 체크리스트를 읽고 알릴 사항이 있을 때 메시지를 보낸다. 다음번에 확인할 항목도 수정할 수 있다. 이와 달리 특정 거래를 다음 주에 확인하는 일이라면 에이전트가 그 작업에 맞는 시각을 예약할 수 있다.

## 실행 사이에 남기는 메모리

저장할 파일을 만드는 일보다 어려운 문제는 어떤 내용을 누구의 다음 작업에 남길지 결정하는 것이다. GTM Agent의 메모리는 처음부터 완성된 영업 매뉴얼일 필요가 없다. 아래의 신호는 들어오는 시점과 적용 범위가 다르다.

| 신호 | 영업 초안에서 얻는 정보 |
|---|---|
| 초기 지식 | 업무 전문가가 기록한 회사 지식으로 첫 초안을 작성한다. |
| 피드백 | 담당자가 고친 문장을 원래 초안과 비교해 담당자별 선호를 기록한다. |
| 후속 결과 | 실제 발송 후 답장이 왔는지 초안과 연결해 작성 방식을 평가한다. |
| 새로 발견한 정보 | 조사 중 고객사의 상태가 달라졌음을 알게 되면 다음 연락 내용을 바꾼다. |

![[assets/runkle-2026-building-persistent-agents/fig05.png]]
*Figure 5: 초기 지식으로 채운 메모리를 피드백, 뒤늦게 확인한 결과, 새로 발견한 사실로 갱신하는 과정*

*Dreaming*은 최근 실행 기록을 다시 읽고 메모리를 정리하는 예약 작업이다. GTM Agent에서는 매주 담당자의 문체 메모를 정리한다. 오래된 내용과 상충하는 선호를 계속 쌓아 두면 다음 초안을 쓸 때 어느 쪽을 따라야 할지 모호해지기 때문이다.

Deep Agents에서는 개인별 선호, 에이전트가 여러 사용자에게 공통으로 적용할 지식, 조직이 공유하는 통상 읽기 전용인 규정을 서로 다른 범위에 둔다. 같은 에이전트와 대화해도 한 영업 담당자의 말투가 다른 담당자의 초안에 적용되지 않도록 하기 위해서다.

## 판단과 실행을 나누는 구조

**Harness**는 모델이 지금 할 일에 맞는 자료와 도구를 받도록 구성하는 소프트웨어다. 런타임은 언제 작업을 시작하고 어디에서 재개할지 관리한다. 실행 환경은 모델이 작성한 코드를 실행하거나 파일과 외부 서비스에 접근할 공간을 제공한다.

원문은 이 구분을 병원에 빗댄다. 의사는 환자의 이력을 종합해 진료하고 필요한 경우 다른 전문의에게 일을 맡긴다. 병원 운영 체계는 예약을 받고 진료 순서를 정하며 동의를 기다리는 동안 기록을 보관한다. 의사가 검사할 때 필요한 장비와 공간은 병원이 별도로 제공한다.

![[assets/runkle-2026-building-persistent-agents/fig06.png]]
*Figure 6: 의사와 병원 운영 체계, 의료 장비의 역할을 Deep Agents, Agent Server, 실행 환경에 대응시킨 그림*

### 필요한 시점에 읽히는 자료

며칠치 대화와 도구의 출력을 매번 모델에 모두 전달하면 한 번에 읽을 수 있는 분량을 초과한다. Deep Agents는 대화가 한도에 가까워지면 요약하고, 큰 입력과 출력은 파일로 옮겨 다시 읽을 수 있게 한다. 긴 자료를 보관하는 위치와 지금 모델에게 보여 줄 내용을 구분하는 방식이다.

Progressive disclosure는 자료의 짧은 설명을 먼저 제공하고 필요한 순간에 전문을 읽게 하는 방식이다. 에이전트는 처음에 스킬의 이름과 설명을 확인한 뒤 현재 업무에 맞는 절차만 연다. 도구 수도 많아지면 도구를 검색한 시점에 상세 명세를 가져온다. 대화 중 요청자가 바뀌면 미들웨어가 그 사용자의 권한에 맞춰 이용 가능한 도구와 스킬을 조정한다.

![[assets/runkle-2026-building-persistent-agents/fig07.png]]
*Figure 7: Deep Agents가 요약, 파일, 비동기 작업, 사용자별 권한을 이용해 현재 작업에 필요한 컨텍스트를 구성한다.*

오래 걸리는 고객사 조사는 비동기 서브에이전트에 맡길 수 있다. 그러면 주 에이전트는 조사 완료를 기다리는 동안에도 Slack 메시지에 답하고 방향을 수정할 수 있다. 조사 결과가 돌아왔을 때 사용자에게 후속 답변을 보낸다. 백그라운드 실행과 사용자 대화의 수명을 분리한 효과다.

![[assets/runkle-2026-building-persistent-agents/fig08.png]]
*Figure 8: 비동기 조사를 맡긴 에이전트는 새 메시지에 먼저 답하고 조사 결과가 돌아오면 사용자에게 전달한다.*

### 실행 순서와 중단 후 복구

Agent Server에서 *thread*는 여러 번의 실행이 이어지는 대화 단위이고 *run*은 그 대화에서 한 번 시작한 실행이다. 채팅, 웹훅, 서브에이전트 완료 통지는 같은 API를 통해 알맞은 대화에 실행을 제출할 수 있다. 예약 작업도 새 대화를 시작하거나 기존 대화를 이어갈 수 있다. 후자를 택하면 매일 점검하는 작업이 전날의 발견을 참고할 수 있다.

![[assets/runkle-2026-building-persistent-agents/fig09.png]]
*Figure 9: Agent Server에서 이벤트가 API와 대기열을 거쳐 실행되고 상태 저장과 업데이트 전송으로 이어지는 경로*

실행 우선순위는 대기 중인 여러 작업 가운데 무엇을 먼저 시작할지 정한다. *Double texting*은 이미 작업이 진행 중인 대화에 새 메시지가 왔을 때의 문제다. 조사가 끝나기 전에 담당자가 고객사를 정정한 경우와, 별개의 고객사 조사를 하나 더 요청한 경우에는 알맞은 처리가 다르다.

| 방식 | 새 메시지가 오면 일어나는 일 |
|---|---|
| Reject | 진행 중인 실행을 유지하고 새 요청을 거절한다. |
| Enqueue | 새 요청을 대기열에 두고 순서가 오면 처리한다. Agent Server의 기본값이다. |
| Interrupt | 현재 실행을 중단한 뒤 새 요청을 처리한다. |
| Rollback | 현재 실행이 남긴 진행 상태를 되돌린 뒤 새 요청을 처리한다. |
| Steer | 새 메시지를 현재 실행에 전달해 이어지는 판단에 반영한다. |

![[assets/runkle-2026-building-persistent-agents/fig10.png]]
*Figure 10: 실행 중 도착한 메시지를 거절하거나 대기시키거나 기존 실행을 중단, 되돌림, 조정하는 다섯 방식*

Durable execution은 실행한 프로세스가 사라져도 다른 작업자가 마지막 저장 지점에서 이어갈 수 있게 하는 방식이다. 그림 11에서는 첫 작업자가 도구를 실행하다 멈추고 두 번째 작업자가 체크포인트부터 해당 단계를 다시 수행한다. 외부 시스템에 요청이 이미 반영됐을 수 있으므로 재시도할 때는 이전 요청의 처리 여부를 확인해야 한다. 서버는 실패가 계속되는 실행에 재시도 한도를 둔다.

승인을 기다릴 때도 같은 방식으로 상태를 보존한다. 사람의 결정이 오기까지 몇 시간이 걸려도 활성 연산 자원을 점유할 필요가 없다. 클라이언트 연결 역시 실행과 독립적이다. 사용자가 노트북 탭을 닫고 휴대전화에서 다시 접속하면 저장된 상태와 최근 이벤트를 받은 뒤 실시간 업데이트를 이어 받는다.

![[assets/runkle-2026-building-persistent-agents/fig11.png]]
*Figure 11: 작업자가 멈추면 다른 작업자가 체크포인트에서 재개하고 승인 대기 중에는 연산 자원을 반납한다.*

### 여러 사용자가 같은 에이전트와 일하는 방식

LangSmith Managed Agents는 Deep Agents와 Agent Server에 메시지 채널, 서비스 연결, 메모리, 샌드박스를 결합한다. 채널은 들어온 메시지를 보낸 사람과 대화에 연결하고 답변을 원래 대화로 보낸다. 같은 사람이 후속 메시지를 보내면 다음 모델 호출에서 진행 방향을 바꾸고, 팀원이 보낸 메시지는 차례를 기다리는 방식으로 처리할 수 있다.

![[assets/runkle-2026-building-persistent-agents/fig12.png]]
*Figure 12: Managed Agents가 Agent Server와 Deep Agents에 메시지 채널, 메모리, 인증 연결, 샌드박스를 결합한 구조*

같은 작업이라도 검토 방식에 따라 편리한 화면이 다르다. GTM Agent에서 영업 담당자는 Slack으로 도착한 이메일 초안 한 건을 그 자리에서 승인한다. 반면 여러 초안을 한꺼번에 검토하려고 LangChain은 전용 웹 화면을 만들었다. 작업 상태가 서버에 있으므로 어느 화면에서 요청했는지와 무관하게 같은 작업을 이어갈 수 있다.

프로젝트에 선언한 정기 일정은 배포할 때 등록된다. 에이전트가 Slack 대화에서 직접 만든 일정은 그 대화와 요청자의 신원을 이어받는다. 따라서 사용자의 개인 요청으로 예약한 작업은 나중에 실행되더라도 해당 사용자의 권한으로 처리하고 결과를 같은 대화에 전달할 수 있다.

생성한 코드나 브라우저를 실행할 때는 대화별 샌드박스를 사용한다. 배포 시 준비한 스냅숏에서 필요한 환경을 복제하고, 장시간 대기할 때는 샌드박스를 쉬게 한다. 무거운 실행이나 샌드박스 장애가 주 에이전트의 진행 상태에 영향을 주지 않도록 둘의 수명을 나눈다. 외부 서비스에 접속할 자격 증명은 요청이 샌드박스 밖으로 나갈 때 프록시가 붙인다.

![[assets/runkle-2026-building-persistent-agents/fig13.png]]
*Figure 13: 에이전트 상태는 샌드박스 밖에 두고 외부 서비스로 보내는 요청에는 프록시가 자격 증명을 붙인다.*

## 운영 기록에서 개선으로 이어지는 과정

Trace는 모델 호출과 도구 실행, 서브에이전트 작업 등 한 실행의 각 단계를 남긴 기록이다. 메일 초안을 만든 날에는 고객이 답장할지 알 수 없다. 며칠 뒤 도착한 답장을 원래 기록과 연결해야 어떤 초안이 실제 반응을 얻었는지 평가할 수 있다. 최종 답변이 그럴듯해도 중간에 같은 도구를 거듭 시도했거나 목표를 중도에 포기한 흔적이 남을 수 있다.

![[assets/runkle-2026-building-persistent-agents/fig14.png]]
*Figure 14: 운영 기록에 평가와 후속 결과를 연결하고 검증한 수정안을 다시 harness에 반영하는 과정*

| 살펴볼 대상 | LangSmith에서 확인하는 방법 |
|---|---|
| 개별 대화 | Trajectory view로 중첩된 기록을 시간순으로 펼쳐 결정이 바뀐 지점을 찾는다. Chat으로 긴 대화나 실험 결과를 조사한다. |
| 여러 실행에 걸친 문제 | AI Search로 같은 도구를 반복한 실행처럼 행동을 기술해 찾는다. Insights는 최근 기록을 사용 유형과 실패 유형으로 묶는다. |
| 배포 전 변경 효과 | 운영 중 실패한 사례를 데이터셋으로 보존하고 프롬프트, 스킬, 코드를 수정할 때 다시 실행한다. |
| 배포 후 변화 | 온라인 평가로 여러 턴의 행동을 채점하고 사용자, 화면, 환경별로 품질과 비용을 확인한다. |
| 개선안의 검증 | Engine은 반복되는 문제에서 회귀 사례와 수정안을 만든다. Engine Goals는 업무 목표를 달성한 실행과 달성하지 못한 실행을 비교한다. |

저자들이 보고한 1억 2천만 건 이상은 LangSmith Engine이 엔지니어의 분석을 도운 누적 trace 수다. 장기 목표의 달성률이나 정확도를 측정한 수치는 제시하지 않는다. 운영자가 실제 개선 여부를 판단하려면 자신의 목표와 연결된 후속 결과를 수집해야 한다.

## 권한 집행과 중지

에이전트가 밤에 다시 깨어났을 때도 적용되는 제한은 모델의 응답과 독립적으로 집행해야 한다. Agent Registry는 에이전트에 영구 식별자와 소유자를 부여하고 개발, 스테이징, 운영 환경을 구분한다. 이 식별자가 있어야 어떤 에이전트의 접근을 차단했는지, 특정 호출에 어떤 규칙을 적용했는지 확인할 수 있다.

![[assets/runkle-2026-building-persistent-agents/fig15.png]]
*Figure 15: 등록된 에이전트의 신원에 따라 모델, 도구, 네트워크 접근을 제한하고 호출 기록을 남기는 구조*

권한을 정할 때는 누가 요청했는지와 어떤 접점에서 요청했는지를 함께 본다. GTM Agent는 공용 Salesforce 자료를 자신의 계정으로 읽는다. 반면 승인한 이메일은 요청한 담당자의 받은편지함에 연결된 자격으로 발송한다. 이메일처럼 개인을 대리하는 도구는 일대일 대화에서만 쓸 수 있고 여러 사람이 참여하는 채널에서는 비활성화한다.

![[assets/runkle-2026-building-persistent-agents/fig16.png]]
*Figure 16: 사용자 요청은 요청자 자격으로, 팀 공용 백그라운드 작업은 에이전트의 서비스 계정으로 실행한다.*

| 집행 지점 | 강제하는 제한과 기록 |
|---|---|
| 모델 요청 | LLM Gateway가 허용 모델과 비용 상한을 적용하고 민감한 데이터가 제공자에게 전달되기 전에 걸러낸다. |
| 도구 실행 | Tool Gateway가 금지된 동작을 차단하거나 승인을 요구한다. 무인 작업에서는 harness가 실행을 멈추고 권한이 있는 검토자에게 승인을 요청한다. |
| 샌드박스 네트워크 | 호스트에서 허용한 외부 주소와 포트만 열고 사설 주소와 클라우드 메타데이터 주소는 기본 차단한다. |
| 중지 | 키를 폐기하거나 차단 규칙을 적용하면 게이트웨이를 거치는 다음 호출부터 효력이 생긴다. Agent Server의 중지 기능은 진행 중이거나 대기 중인 실행을 함께 중단한다. |
| 사후 확인 | 호출 기록을 trace와 연결해 누구의 권한으로 어떤 규칙이 적용됐는지 확인한다. Tool Gateway는 호출 인자와 결과를 저장하지 않는다. |

## 한계

메모리가 바뀌면 코드를 배포하지 않은 날에도 같은 요청에 대한 행동이 달라질 수 있다. 오프라인 평가로 이전 실패의 재발을 확인하면서 온라인 평가로 새로 생긴 문제를 찾아야 하는 이유다. 운영 기록의 범위도 명확히 해야 한다. 예를 들어 게이트웨이의 차단 기록은 적용된 규칙을 보여 주지만 도구가 받은 인자 전체를 복원하는 자료는 아니다.

이 글은 제품 설계와 현장 사례를 담은 LangChain의 해설이다. Actively의 업무 재편이나 GTM Agent의 화면 구성은 구체적으로 설명하지만, 다른 설계와의 통제 실험이나 도입 전후의 비용 절감률은 보고하지 않는다.

## 핵심 용어

| 용어 | 뜻 |
|---|---|
| motion | 고객사 여러 곳을 가로질러 한 에이전트가 책임지는 영업 업무 |
| dreaming | 이후 실행이 참고할 메모리를 최근 실행 기록으로 갱신하는 예약 작업 |
| double texting | 실행 중 새로 도착한 메시지를 기존 실행과 어떻게 조율할지 정하는 문제 |
| durable execution | 저장된 진행 상태와 승인 정보를 사용해 장애나 대기 후에 이어가는 실행 방식 |
| connection | 서비스 계정이나 요청자 계정으로 인증해 외부 서비스와 연결하는 단위 |

## 관련 페이지

- [[agents/runkle-2026-the-art-of-loop-engineering|에이전트의 네 가지 실행 루프]]에서 일정에 따른 재실행과 평가 결과에 따른 harness 개선을 각각의 루프로 살펴볼 수 있다.
- [[agents/langchain-2026-how-stripe-built-kai-on|Stripe의 Kai와 Deep Agents]]는 파일 시스템과 요약 미들웨어가 긴 대화를 어떻게 지원하는지 보여 준다.
