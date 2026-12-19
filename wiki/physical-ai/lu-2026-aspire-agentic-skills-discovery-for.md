---
title: "ASPIRE: Agentic /Skills Discovery for Robotics"
type: paper
year: 2026
category: physical-ai
raw_path: raw/papers/lu-2026-aspire-agentic-skills-discovery-for-v2.pdf
raw_filename: "lu-2026-aspire-agentic-skills-discovery-for-v2.pdf"
source_collection: external
authors: "Runyu Lu, Yubo Wu, Ethan Kou, Haotian Lin, Letian Fu, Wenli Xiao, Ajay Mandlekar, Yinzhen Xu, Guanya Shi, Ken Goldberg, Ang Chen, Mosharaf Chowdhury, Jan Kautz, Yuke Zhu, Linxi 'Jim' Fan, Guanzhi Wang"
arxiv_id: "2607.00272v2"
url: "https://arxiv.org/pdf/2607.00272"
tags: [physical-ai, robot-learning, manipulation, sim2real]
source: lu-2026-aspire-agentic-skills-discovery-for-v2.md
sources:
  - lu-2026-aspire-agentic-skills-discovery-for-v2.md
  - nvidia-2026-aspire-agentic-skills-discovery-for.md
  - nvlabs-aspire.md
  - lu-2026-aspire-agentic-skills-discovery-for.md
project_url: "https://research.nvidia.com/labs/gear/aspire/"
repo_url: "https://github.com/NVlabs/ASPIRE"
figures:
  - id: fig01
    label: Figure 1
    kind: figure
    file: assets/lu-2026-aspire-agentic-skills-discovery-for/fig01.png
    raw: raw/papers/lu-2026-aspire-agentic-skills-discovery-for-figures/fig01.png
    caption: "ASPIRE 시스템 전체 구조. robot execution engine이 multimodal trace를 내보내고, coordinator가 과제마다 actor agent를 배정해 iterative debugging과 evolutionary search를 실행한다. 검증된 수정은 skill library에 쌓여 다음 actor에게 in-context guidance로 제공되고, 시뮬레이션에서 발견한 스킬은 실제 로봇으로도 전이된다"
    page: 2
    bbox_norm: [0.0947, 0.0939, 0.9094, 0.4493]
    strategy: caption-region
    curated: true
  - id: fig02
    label: Figure 2
    kind: figure
    file: assets/lu-2026-aspire-agentic-skills-discovery-for/fig02.png
    raw: raw/papers/lu-2026-aspire-agentic-skills-discovery-for-figures/fig02.png
    caption: "trace 기반 디버깅 사례. BEHAVIOR-1K 라디오 집기 과제에서 (a) ego-view 키프레임, (b) primitive trace가 반복된 PLANNING_ERROR를 지목하고, (c) 에이전트가 접근 각도를 바꾸는 코드를 작성해 성공한 뒤 그 수정이 Multi-Angle Approach 스킬로 승격된다"
    page: 4
    bbox_norm: [0.0947, 0.0939, 0.9053, 0.4109]
    strategy: caption-region
    curated: true
  - id: fig03
    label: Figure 3
    kind: figure
    file: assets/lu-2026-aspire-agentic-skills-discovery-for/fig03.png
    raw: raw/papers/lu-2026-aspire-agentic-skills-discovery-for-figures/fig03.png
    caption: "skill library 구성. 위쪽은 localization, motion primitive, navigation 대표 항목의 문제와 적용 조건과 코드 스케치, 가운데는 6개 범주로 확장된 라이브러리 전경, 아래는 시뮬레이션에서 발견해 실제 로봇으로 옮긴 4개 스킬"
    page: 5
    bbox_norm: [0.0559, 0.1578, 0.917, 0.7074]
    strategy: caption-region
    curated: true
  - id: fig04
    label: Figure 4
    kind: figure
    file: assets/lu-2026-aspire-agentic-skills-discovery-for/fig04.png
    raw: raw/papers/lu-2026-aspire-agentic-skills-discovery-for-figures/fig04.png
    caption: "세 벤치마크 성능 비교. (a) LIBERO-Pro 세 suite의 Pos와 Task 항목, (b) Robosuite 7개 과제, (c) BEHAVIOR-1K 두 가사 과제. 상당수 항목에서 사람이 작성한 프로그램(Human)을 넘어선다"
    page: 8
    bbox_norm: [0.0927, 0.0939, 0.9055, 0.6386]
    strategy: caption-region
    curated: true
  - id: fig05
    label: Figure 5
    kind: figure
    file: assets/lu-2026-aspire-agentic-skills-discovery-for/fig05.png
    raw: raw/papers/lu-2026-aspire-agentic-skills-discovery-for-figures/fig05.png
    caption: "LIBERO-Pro Long zero-shot 전이. (a) N=90 라이브러리와 baseline 비교, (b) 라이브러리 크기 N이 커질수록 Pos와 Task 성공률이 함께 상승한다"
    page: 9
    bbox_norm: [0.0947, 0.0939, 0.9053, 0.3343]
    strategy: caption-region
    curated: true
  - id: fig06
    label: Figure 6
    kind: figure
    file: assets/lu-2026-aspire-agentic-skills-discovery-for/fig06.png
    raw: raw/papers/lu-2026-aspire-agentic-skills-discovery-for-figures/fig06.png
    caption: "ablation. (a)(b) 누적 막대가 기본 시스템, execution engine 추가분, evolutionary search 추가분을 구분해 보여준다. (c) evolutionary search 회차별 평균 성공률"
    page: 11
    bbox_norm: [0.0947, 0.0939, 0.9053, 0.2346]
    strategy: caption-region
    curated: true
  - id: tab01
    label: Table 1
    kind: table
    file: assets/lu-2026-aspire-agentic-skills-discovery-for/tab01.png
    raw: raw/papers/lu-2026-aspire-agentic-skills-discovery-for-figures/tab01.png
    caption: "실제 로봇 cross-embodiment 스킬 전이. 3개 과제에서 스킬 검색 유무에 따른 토큰 소모와 성공률 비교"
    page: 10
    bbox_norm: [0.0799, 0.1829, 0.9221, 0.3021]
    strategy: manual
    curated: true
  - id: v2-fig06
    label: Figure 6
    kind: figure
    file: assets/lu-2026-aspire-agentic-skills-discovery-for-v2/fig06.png
    raw: raw/papers/lu-2026-aspire-agentic-skills-discovery-for-v2-figures/fig06.png
    caption: "양팔로 큐브 한 층을 돌리는 순서와 회전당 토큰 및 시간"
    page: 11
    bbox_norm: [0.0947, 0.2989, 0.9053, 0.5139]
    strategy: caption-region
    curated: true
    from_source: lu-2026-aspire-agentic-skills-discovery-for-v2
  - id: fig08
    label: Figure 8
    kind: figure
    file: assets/lu-2026-aspire-agentic-skills-discovery-for-v2/fig08.png
    raw: raw/papers/lu-2026-aspire-agentic-skills-discovery-for-v2-figures/fig08.png
    caption: "빈 라이브러리로 시작한 12개 모델의 과제당 API 비용과 성공률"
    page: 14
    bbox_norm: [0.154, 0.0992, 0.846, 0.3806]
    strategy: caption-region
    curated: true
    from_source: lu-2026-aspire-agentic-skills-discovery-for-v2
  - id: fig09
    label: Figure 9
    kind: figure
    file: assets/lu-2026-aspire-agentic-skills-discovery-for-v2/fig09.png
    raw: raw/papers/lu-2026-aspire-agentic-skills-discovery-for-v2-figures/fig09.png
    caption: "LIBERO-Pro 네 과제군에서 모델별 성공률과 후보 탐색의 추가 효과"
    page: 14
    bbox_norm: [0.0799, 0.5179, 0.5441, 0.7921]
    strategy: manual
    curated: true
    from_source: lu-2026-aspire-agentic-skills-discovery-for-v2
  - id: fig10
    label: Figure 10
    kind: figure
    file: assets/lu-2026-aspire-agentic-skills-discovery-for-v2/fig10.png
    raw: raw/papers/lu-2026-aspire-agentic-skills-discovery-for-v2-figures/fig10.png
    caption: "낮은 선반에 책을 밀어 넣고 장애물 너머로 접시를 옮기는 전략 비교"
    page: 15
    bbox_norm: [0.0947, 0.0939, 0.9054, 0.4418]
    strategy: caption-region
    curated: true
    from_source: lu-2026-aspire-agentic-skills-discovery-for-v2
  - id: fig13
    label: Figure 13
    kind: figure
    file: assets/lu-2026-aspire-agentic-skills-discovery-for-v2/fig13.png
    raw: raw/papers/lu-2026-aspire-agentic-skills-discovery-for-v2-figures/fig13.png
    caption: "정면 경로가 막힐 때 물체 주위의 다섯 방향에서 접근 지점을 찾는 방법"
    page: 23
    bbox_norm: [0.1144, 0.0939, 0.8856, 0.3186]
    strategy: caption-region
    curated: true
    from_source: lu-2026-aspire-agentic-skills-discovery-for-v2
  - id: fig14
    label: Figure 14
    kind: figure
    file: assets/lu-2026-aspire-agentic-skills-discovery-for-v2/fig14.png
    raw: raw/papers/lu-2026-aspire-agentic-skills-discovery-for-v2-figures/fig14.png
    caption: "병의 긴 방향에 맞춰 그리퍼를 정렬하고 두 단계로 닫는 방법"
    page: 23
    bbox_norm: [0.1144, 0.378, 0.8856, 0.5849]
    strategy: caption-region
    curated: true
    from_source: lu-2026-aspire-agentic-skills-discovery-for-v2
  - id: fig17
    label: Figure 17
    kind: figure
    file: assets/lu-2026-aspire-agentic-skills-discovery-for-v2/fig17.png
    raw: raw/papers/lu-2026-aspire-agentic-skills-discovery-for-v2-figures/fig17.png
    caption: "에이전트의 명령과 YAM의 실행 결과가 MCP를 거쳐 오가는 구조"
    page: 28
    bbox_norm: [0.1737, 0.2765, 0.8258, 0.4783]
    strategy: caption-region
    curated: true
    from_source: lu-2026-aspire-agentic-skills-discovery-for-v2
  - id: fig18
    label: Figure 18
    kind: figure
    file: assets/lu-2026-aspire-agentic-skills-discovery-for-v2/fig18.png
    raw: raw/papers/lu-2026-aspire-agentic-skills-discovery-for-v2-figures/fig18.png
    caption: "양팔 YAM의 병뚜껑 열기, 알약 담기, 컵 쌓기, 큐브 조작 장면"
    page: 29
    bbox_norm: [0.1737, 0.3064, 0.8263, 0.6335]
    strategy: caption-region
    curated: true
    from_source: lu-2026-aspire-agentic-skills-discovery-for-v2
  - id: fig19
    label: Figure 19
    kind: figure
    file: assets/lu-2026-aspire-agentic-skills-discovery-for-v2/fig19.png
    raw: raw/papers/lu-2026-aspire-agentic-skills-discovery-for-v2-figures/fig19.png
    caption: "맨 아래 서랍과 전자레인지에서 그리퍼 각도와 잡는 위치의 차이"
    page: 40
    bbox_norm: [0.0947, 0.385, 0.9054, 0.733]
    strategy: caption-region
    curated: true
    from_source: lu-2026-aspire-agentic-skills-discovery-for-v2
---

## 요약

로봇이 테이블 위의 라디오를 찾았는데도 집으러 가지 못했다. 카메라로 라디오를 찾아 위치 계산까지 마친 상태였다. 로봇이 서려고 한 지점이 테이블 가장자리와 너무 가까워 경로 계산이 번번이 실패했다.

ASPIRE는 이런 실패를 보고 코딩 에이전트가 로봇 제어용 Python 프로그램을 고치는 시스템이다. 라디오 사례에서 에이전트는 물체를 바라보는 방향을 바꿔 가며 접근할 수 있는 지점을 찾았다. 다른 에이전트가 이 방법으로 문제를 다시 푸는 데 성공하면 **어떤 상황에서 무엇을 바꿀지**를 스킬로 기록해 다음 과제에 전달한다.

[프로젝트 사이트](https://research.nvidia.com/labs/gear/aspire/)에서 수정 전후의 동작을 볼 수 있다. [논문 개정판](https://arxiv.org/pdf/2607.00272)은 효과를 측정한 조건을, [공개 저장소](https://github.com/NVlabs/ASPIRE)는 실험별 실행 절차를 설명한다.

| 확인하려는 효과 | 실험에서 바꾼 조건 | 결과 |
|---|---|---|
| 실행 기록을 보고 고칠 수 있는가 | Opus 4.6에 예제만 제공한 뒤 실행 엔진과 스킬을 추가하고 여러 후보를 탐색 | 단기 과제 성공률 14% → 62% → 72% |
| 처음 보는 과제에도 유용한가 | 추가 디버깅 없이 빈 라이브러리와 90개 과제에서 모은 라이브러리를 비교 | 여러 단계가 필요한 과제에서 4.7% → 30.5% |
| 모델이 달라지면 어떤가 | Opus 5.5로 단기 과제와 여러 단계로 구성된 과제를 함께 평가 | LIBERO-Pro 80개 조건에서 평균 약 99% |
| 실제 로봇에서도 경험이 쌓이는가 | 양팔 로봇이 같은 세션에서 큐브를 세 번 시도 | 완료한 면 회전당 16분 58초 → 7분 48초 → 3분 5초 |

## 배경

### 로봇의 동작을 코드로 표현하는 이유

로봇이 지금 보고 있는 장면과 자기 팔의 상태를 observation이라고 한다. 모터나 그리퍼에 내릴 명령이 action이고, observation을 바탕으로 다음 action을 정하는 규칙이 policy다. code-as-policy 방식에서는 언어 모델이 물체를 찾고 경로를 계산하고 팔을 움직이는 함수를 조합해 이 규칙을 프로그램으로 작성한다.

프로그램을 읽어도 최종 결과만으로는 코드의 어느 부분을 고쳐야 할지 알기 어렵다. 예를 들어 그릇이 제자리에 남아 있다면 다른 그릇을 골랐을 수도 있고, 목표를 제대로 찾고도 그리퍼가 허공에서 닫혔을 수도 있다. 전자는 물체를 고르는 코드를, 후자는 손을 가져가는 위치와 그리퍼를 닫는 시점을 먼저 확인해야 한다.

ASPIRE는 로봇 엔지니어가 실패 직전의 영상과 함수 반환값을 함께 살피는 과정을 에이전트가 수행할 수 있게 한다. 코드를 수정하는 동안 언어 모델의 가중치는 고정된다. 경험이 쌓이면서 바뀌는 것은 과제별 프로그램과 다음 프로그램을 작성할 때 참조하는 문서다.

## 핵심 개념

### 한 번의 실행에서 다음 과제로

primitive는 로봇 프로그램이 호출하는 기본 기능 한 가지다. 예를 들어 `get_observation()`은 장면을 읽고 `plan_grasp(...)`는 물체를 쥘 방법을 계산한다. 실행 엔진은 각 호출의 입출력과 직전 및 직후 화면을 연결해 시간순으로 보관한다. 이 기록을 multimodal trace라고 한다.

하나의 프로그램을 실행해 결과를 얻는 과정을 rollout이라고 한다. 에이전트는 실패한 rollout의 trace에서 문제가 생긴 호출을 골라 코드를 수정한다. 이때 현재 장면에만 맞는 좌표와 다른 장면에서도 쓸 수 있는 수정법을 구분해야 한다.

![[assets/lu-2026-aspire-agentic-skills-discovery-for/fig01.png]]
*Figure 1. 위쪽의 주황색 화살표는 에이전트가 보낸 프로그램이고 파란색은 로봇이 돌려준 실행 기록이다. 아래 초록색 영역의 지식은 과제가 끝난 뒤에도 남는다(6월 보고서, 2쪽).*

| 역할 | 받는 정보 | 다음 단계에 넘기는 결과 |
|---|---|---|
| coordinator | 과제 목록과 현재 skill library | 담당 에이전트에 배정할 과제와 참고할 스킬 |
| actor | 과제 설명, 프로그램, 실행 기록 | 검증한 수정 코드와 실패 원인, 재사용할 스킬 후보 |
| verifier | 제안된 스킬과 원 과제의 일부 초기 배치 | 독립적으로 재현했는지에 대한 판정 |

skill library는 검증을 통과한 수정법을 모은 문서 집합이다. 각 actor는 다른 actor의 전체 대화나 원본 영상을 이어받지 않고 이 문서에서 필요한 지침을 얻는다. 개정판 2.2절은 새 에이전트가 독립적으로 검증하는 단계를 구체적으로 설명한다.

## 방법

### 라디오 앞에서 경로가 막힌 원인

BEHAVIOR-1K의 라디오 집기 과제에서는 물체가 있는 곳과 로봇이 멈출 곳을 따로 계산한다. 두 지점을 구분하면 아래 그림의 초록색 검출 성공과 빨간색 이동 실패가 연이어 나타나는 이유가 보인다.

![[assets/lu-2026-aspire-agentic-skills-discovery-for/fig02.png]]
*Figure 2. 왼쪽 카메라 화면을 가운데의 같은 색 기록과 맞춰 읽는다. 오른쪽 코드는 접근 방향을 바꿔 이동을 다시 시도한다(6월 보고서, 4쪽).*

| 순서 | 실행 기록에서 확인한 사실 | 코드 수정에 주는 단서 |
|---|---|---|
| 1. 라디오 찾기 | 카메라에서 라디오를 검출하고 위치와 방향을 얻었다 | 검출 결과를 다음 단계에서 사용할 수 있다 |
| 2. 접근 시도 | `navigate_to_pose`가 반복해서 `PLANNING_ERROR`를 반환했다 | 그리퍼를 닫기 전에 이동 경로 계산이 실패했다 |
| 3. 목표 지점 확인 | 로봇이 멈출 곳이 테이블 가장자리에서 약 20cm 이내였다 | 충돌 방지 여유 공간과 겹치므로 같은 지점으로 재시도해도 경로가 막힌다 |
| 4. 접근 방향 변경 | 옆으로 이동한 뒤 라디오 위치를 다시 측정하고 집었다 | 물체 주변에서 다른 접근 지점을 탐색하는 방법을 재사용할 수 있다 |

그림 2의 가운데 기록을 보면 처음 설정한 목표 세 곳에서 모두 경로 계산이 실패했다. 에이전트는 라디오를 중심으로 반경 0.7m 지점들을 검토해 서쪽에 있는 후보에서 경로를 찾았다. 이동한 뒤 다시 측정한 결과로 팔을 움직였고, 물체를 들어 올린 뒤에도 손에 남아 있음을 나타내는 `in_hand=True`를 확인했다.

그림 13은 이 경험을 다른 물체에도 적용할 수 있도록 정리한 스킬이다. 라디오 사례에서 나온 좌표는 사라지고 현재 로봇과 물체를 잇는 방향을 기준으로 접근 후보를 생성하는 계산이 남았다. 따라서 다른 장면에서는 물체 위치가 달라지면 후보 지점도 함께 바뀐다.

![[assets/lu-2026-aspire-agentic-skills-discovery-for-v2/fig13.png]]
*Figure 13. 왼쪽에는 적용 조건, 오른쪽에는 물체를 중심으로 정면과 좌우 90도, 좌우 45도를 시험하는 코드가 있다(개정판, 23쪽).*

### 실행 기록을 읽는 기준

함수 호출과 화면을 연결해 두면 긴 영상에서 문제가 생긴 구간을 다시 찾을 필요가 줄어든다. 6월 보고서 부록 E.3의 JSON 예시는 호출 순번 `step`, 함수명과 인자, 소요 시간 `duration_ms`, 결과 요약과 화면 저장 여부를 기록한다. 예를 들어 `segment_text_prompt`의 결과에는 검출 영역의 개수와 점수, 경계 상자, 화면에서 차지한 면적이 남는다.

아래 신호는 원인을 좁히기 위한 단서다. 그리퍼 폭의 의미는 물체의 두께에 따라 달라지므로 실제 영상에서 물체가 함께 움직이는지도 확인해야 한다.

| trace 신호 | 해석 |
|---|---|
| 그리퍼를 닫은 뒤 틈이 크다 | 물체를 제대로 잡았을 가능성이 높다 |
| 그리퍼를 닫은 뒤 틈이 중간 정도다 | 물체가 불안정하게 걸렸을 수 있다 |
| 그리퍼를 닫은 뒤 틈이 작다 | 허공을 잡았을 가능성이 높다 |
| 영상에서 검출한 영역이 없다 | 검출 프롬프트가 부적절하거나 물체가 가려졌다 |
| 역기구학 계산에서 해를 찾지 못했다 | 목표 위치와 자세를 만족하는 관절 구성을 찾지 못했다 |
| 초기 단계에서 중단됐다 | 표준 출력과 오류 로그 요약을 먼저 확인한다 |

### 수정법을 스킬로 등록하는 과정

라디오를 집은 프로그램에는 해당 장면에서만 유효한 정보가 많다. 여러 과제에 남길 부분은 장애물 가까이에서 이동 오류가 반복될 때 다른 방향을 시험하는 규칙이다. ASPIRE는 이를 Multi-Angle Approach라는 이름으로 기록한다.

| 스킬의 항목 | 라디오 사례에서 기록할 내용 |
|---|---|
| 문제 | 물체를 검출했으나 같은 접근 방향에서 경로 오류가 반복됨 |
| 적용 조건 | 이동 목표가 장애물의 충돌 방지 영역과 겹침 |
| 수정법 | 물체 주위에 여러 접근 지점을 만들고 경로를 찾을 수 있는 방향을 선택 |
| 출처 | BEHAVIOR-1K 라디오 집기 과제와 검증에 사용한 초기 배치 |

actor는 디버깅에 사용한 장면의 성공률과 과제 고유의 예외도 보고한다. verifier는 제안 문서만 받아 원 과제의 일부 배치에서 스킬을 적용해 보고 재현 여부를 기록한다. coordinator는 허용한 API를 썼는지 확인한 뒤 재현에 성공하고 다른 상황에서도 쓸 수 있는 항목을 등록한다.

![[assets/lu-2026-aspire-agentic-skills-discovery-for/fig03.png]]
*Figure 3. 위에서부터 스킬 한 항목의 내부 구조, 여러 과제에서 모은 항목, 실제 로봇에 적용한 예시다. 아래 네 가지 예시 중 정량 비교는 그릇과 서랍, 캔 세 과제를 다룬다(6월 보고서, 5쪽).*

### 물체에 따라 달라지는 수정법

경로를 찾는 문제와 물체를 쥐는 문제는 서로 다른 증거를 요구한다. 예를 들어 와인병은 목표 위치까지 그리퍼를 옮기는 데 성공해도 손가락을 닫는 동안 병이 기울 수 있다. 이때는 그리퍼가 병의 어느 방향에서 닫히는지와 힘이 전달되는 순서를 확인한다.

![[assets/lu-2026-aspire-agentic-skills-discovery-for-v2/fig14.png]]
*Figure 14. 왼쪽은 병이 넘어지는 조건이고 오른쪽은 방향을 맞추고 두 단계로 그리퍼를 닫은 뒤 천천히 들어 올리는 예시다(개정판, 23쪽).*

아래 표의 OBB는 물체 방향에 맞춰 물체를 감싸는 직육면체다. 긴 변과 짧은 변은 그리퍼가 수평면에서 회전할 각도인 yaw를 정하는 단서다. 부록 A는 실제로 발견한 스킬을 여섯 범주로 분류한다.

| 범주 | 대표 항목 | 문제 | 수정 전략 |
|---|---|---|---|
| debugging | Failure Pattern | 우연한 실패에 맞춰 코드를 고칠 수 있다 | 시행들을 (증상, 적용 조건) 쌍으로 묶고 2회 이상 반복된 쌍만 등재 후보로 올린다 |
| localization | Multi-Object Disambiguation | 예시에서 SAM3는 "front bowl" 같은 공간 수식어를 이해하지 못하고 그릇을 전부 반환한다 | 수식어가 가리키는 축으로 후보를 정렬한다. front와 back은 X축, left와 right는 Y축 기준이다 |
| navigation | Multi-Angle Approach | 직선으로 접근하면 경로 계산이 실패해 목표에서 멀리 떨어진 곳에 멈춘다 | 접근 벡터를 직진, ±90도, ±45도의 5개 방향으로 돌려 첫 성공을 채택한다 |
| grasping | Bottle | 그리퍼가 병 표면에 비스듬히 닿으면 병이 넘어질 수 있다 | OBB 장축에 yaw를 맞추고 그리퍼 폭을 최대 폭의 50%와 70%로 차례로 설정한 뒤 천천히 들어 올린다 |
| motion primitive | Linear Push | 높이 2cm 미만 납작한 물체는 그리퍼가 아래로 들어가기 어렵다 | 집는 대신 바닥면을 따라 미는 2차원 이동으로 바꾼다 |
| scene reasoning | OBB Axis Semantics | 길쭉한 물체는 잘못된 축으로 쥐면 기울거나 떨어진다 | OBB를 계산해 원통형은 장축, 납작한 물체는 단축에 yaw를 맞춘다 |

### 여러 프로그램을 시험하는 탐색

접시를 밀어야 하는데 앞에 다른 그릇이 있으면 미는 각도만 조금씩 바꿔도 해결하기 어렵다. 먼저 그릇을 치우거나 접시를 들어 장애물을 넘는 방법도 있다. ASPIRE는 서로 다른 가설을 코드로 작성해 실행 결과로 비교한다. 논문은 이 과정을 evolutionary search라고 부른다.

seed는 물체 위치와 로봇의 초기 상태 등을 결정하는 값이다. 같은 seed로 장면을 재현하면 서로 다른 코드가 같은 상황에서 어떻게 작동하는지 비교할 수 있다. 디버깅에 쓴 장면에만 맞춘 수정을 걸러내기 위해 성능 평가는 별도 seed에서 진행한다.

| 단계 | 개정판 알고리즘 1의 동작 |
|---|---|
| 출발점 | 초기 프로그램을 디버깅용 seed에서 실행해 점수와 trace를 기록한다 |
| 후보 생성 | 지금까지 상위 세 프로그램과 실패 기록, 스킬을 참조해 서로 다른 후보 K개를 만든다 |
| 비교 | 같은 디버깅용 seed에서 실행하고 최고점이 오르면 보관할 프로그램을 교체한다 |
| 종료 | 최고점이 기준값에 도달하거나 정해 둔 T회가 끝나면 탐색을 멈춘다 |
| 평가 | 디버깅 이력에서 수정 패턴을 추출한 뒤 확정한 프로그램을 평가용 seed에서 한 번 실행한다 |

6월 보고서 부록 E.4에서는 각 후보의 설명에 가설과 기존 후보와의 차이, 가설이 틀렸을 때 예상되는 실패를 기록한다. 특정 seed에서만 통하는 좌표나 영상 범위를 코드에 고정하지 않도록 한다.

회차 사이에는 `task_analysis.md`로 장면 설명과 가설을 전달한다. 실제 시험에서 실패한 방법과 작업 공간 제약으로 시도하지 못한 방법을 구분한다. 예를 들어 손목을 회전하는 방법을 새로 발견하면 그동안 접근하지 못한 방향을 다시 시험할 수 있다.

### 책과 접시를 옮기는 네 가지 전략

아래 그림은 같은 목표라도 프로그램이 선택한 동작 순서가 달라지는 사례다. 위에서 아래로 사람의 시연 데이터(demonstration)와 네 모델의 결과가 이어진다. 각 행은 한 번의 실행을 보여주며 모델별 백분율은 별도로 50개 배치에서 평가한 성공률이다.

![[assets/lu-2026-aspire-agentic-skills-discovery-for-v2/fig10.png]]
*Figure 10. 왼쪽에서는 책에서 손을 떼는 시점을, 오른쪽에서는 접시가 장애물을 통과하는 방식을 비교할 수 있다(개정판, 15쪽).*

| 코딩 모델 | 선반 아래에 책 놓기 | 화구 앞에 접시 놓기 |
|---|---|---|
| Claude Opus 4.6 | 책을 선반 위로 옮기고 멈춤, 0% | 밀어도 접시가 움직이지 않음, 0% |
| Claude Opus 5 | 책을 눕혔으나 한 칸 위에 놓음, 2% | 접시를 놓치고 그릇을 끌어옴, 0% |
| Claude Opus 5.5 | 책을 건드려 눕힌 뒤 밀어 넣음, 68% | 그릇과 상자를 치우고 접시를 밀어 옮김, 84% |
| GPT-6 Astra | 책을 눕혀 손에서 놓고 밀어 넣음, 22% | 접시를 들어 장애물 위로 옮김, 62% |

선반 아래 틈은 책을 세워 쥔 손까지 들어가기에는 낮다. 사람은 책 윗부분을 잡아 기울이지만 두 모델은 책을 놓은 다음 밀었다. 이 사례에서 추가 탐색까지 허용하자 책 놓기 성공률은 Opus 5.5에서 68%에서 100%로, Astra에서 22%에서 96%로 올랐다.

접시 사례는 출발 배치도 확인해야 한다. 사람의 원본 영상에서는 접시 앞이 비어 있고 위치를 바꾼 평가 장면에서는 그릇과 상자가 가로막는다. 두 영상은 전략을 비교하는 예시이며 사람이 같은 장애물을 피해 움직였을 때의 성공률은 제시하지 않는다.

![[assets/lu-2026-aspire-agentic-skills-discovery-for-v2/fig19.png]]
*Figure 19. 왼쪽의 아래쪽 서랍을 열 때는 손끝이 손잡이 뒤에 닿아야 한다. 오른쪽에서는 컵을 어느 방향으로 쥐느냐에 따라 문을 닫을 공간이 달라진다(개정판, 40쪽).*

서랍 앞에서 손을 수평으로 유지한 Opus 5는 가운데 손잡이에 걸렸다. Opus 5.5와 Astra는 손끝을 아래 손잡이 뒤에 걸어 당겨 각각 90%와 92%를 기록했다.

전자레인지에서는 컵 가장자리를 잡으면 컵을 눕혀야 해서 손잡이가 밖으로 튀어나오고 문이 걸렸다. 손잡이를 쥐고 컵을 세운 채 밀어 넣은 두 모델은 각각 96%와 98%였다. 그림 10과 19의 수치는 논문 부록 F의 사례 연구용 실행에서 측정했으므로 아래 전체 벤치마크의 과제별 수치와 다를 수 있다.

## 시뮬레이션 평가

### 실험 환경과 평가 배치

6월 보고서는 MuJoCo Playground를 바탕으로 한 로봇 프로그래밍 프레임워크 CaP-X를 실행 환경으로 소개한다. 개정판 3.1절과 부록 G에서는 세 벤치마크에 공통 API를 제공하는 실행 환경과 공개 코드의 구조를 설명한다.

기본 실험은 Claude Code에서 Opus 4.6을 사용했다. 한 번에 처리할 수 있는 컨텍스트의 길이는 100만 토큰이다. 프로그램이 이용할 수 있는 물체 검출과 기하 계산, 경로 생성 API를 고정하고 코드를 고칠 때 쓰는 장면과 최종 평가에 쓸 장면을 나눴다.

| 벤치마크 | 측정 대상 | 디버깅 seed | 평가 seed |
|---|---|---|---|
| LIBERO-Pro | 물체, 목표, 공간 관계를 바꾼 짧은 과제 | 51~65 | 1~50 (과제군과 교란 조건마다 10개 과제) |
| Robosuite | 접촉이 많은 한 팔 및 양팔 과제 | 101~125 | 1~100 (과제당 100회) |
| BEHAVIOR-1K | 집 안에서 이동한 뒤 물체를 집는 과제 | 26~35 | 1~25 |

LIBERO-Pro와 Robosuite에서 ASPIRE는 한 과제에 프로그램 하나를 확정하고 평가용 모든 배치에 적용한다. 비교 대상인 CaP-Agent0는 배치마다 코드를 새로 생성하며 실행 중 추가 추론과 재시도를 허용한다. BEHAVIOR-1K에서는 ASPIRE도 현재 trace에 따라 다음 코드 블록을 생성한다(개정판 3.3절).

![[assets/lu-2026-aspire-agentic-skills-discovery-for/fig04.png]]
*Figure 4. 위쪽은 물체 위치와 지시문을 바꾼 결과이고 아래쪽은 접촉이 많은 조작과 이동 후 집기 결과다. 초록색이 Opus 4.6을 쓴 ASPIRE다(6월 보고서, 8쪽).*

### 물체 배치와 지시문을 바꾼 실험

LIBERO-Pro의 Pos는 물체의 초기 위치를 바꾼 조건이고 Task는 로봇에 과제를 지정하는 지시문(instruction)을 바꾼 조건이다. Object, Goal, Spatial 세 과제군마다 10개 과제를 두 조건에서 평가하므로 총 60개다. 각 조건에서 평가용 배치 50개를 사용했다. 표의 OpenVLA와 π₀ 계열은 영상과 언어를 받아 로봇 명령을 만드는 VLA 모델이다.

| 방법 | object Pos | object Task | goal Pos | goal Task | spatial Pos | spatial Task | 종합 Pos | 종합 Task | 전체 |
|---|---|---|---|---|---|---|---|---|---|
| OpenVLA | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| π₀ | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| π₀.₅ | 17% | 1% | 38% | 0% | 20% | 1% | 25% | 1% | 13% |
| CaP-Agent0 | 22% | 18% | 26% | 17% | 12% | 14% | 20% | 16% | 18% |
| ASPIRE | 98% | 95% | 81% | 45% | 51% | 60% | 77% | 67% | 72% |

ASPIRE의 종합 성공률은 72%로 CaP-Agent0의 18%보다 54%p 높다. 논문 3.4절은 두 교란 조건을 평균해 과제군별 최고 비교 성적과의 차이를 Object 77%p, Goal 41.5%p, Spatial 42.5%p로 보고한다.

Object에서는 두 조건 모두 95% 이상이지만 Goal에서는 위치를 바꿀 때 81%, 지시문을 바꿀 때 45%였다. 전체 평균만 보면 이 36%p 차이를 놓치기 쉽다.

OpenVLA와 π₀는 이 평가에서 과제를 완수한 사례가 없었다. π₀.₅는 위치 교란 평균 25%, 지시문 교란 평균 1%였다. 이 수치는 연구팀이 선택한 과제와 평가 조건에서 측정한 값이며 실패한 원인을 점수만으로 구분하기는 어렵다.

### 양팔로 물체를 주고받는 실험

| 과제 | CaP-Agent0 | ASPIRE | 변화 |
|---|---|---|---|
| cube_lift | 97% | 97% | 유지 |
| cube_stack | 98% | 99% | +1%p |
| cube_restack | 89% | 100% | +11%p |
| spill_wipe | 100% | 99% | -1%p |
| two_arm_handover | 20% | 92% | +72%p |
| two_arm_lift | 74% | 71% | -3%p |
| nut_assembly | 0% | 9% | +9%p |
| 평균 | 68% | 81% | +13%p |

Robosuite에서 평균은 13%p 올랐고 가장 큰 차이는 한 팔에서 다른 팔로 물체를 넘기는 과제에서 나타났다. 이 과제는 20%에서 92%로 72%p 상승했다. 반면 양팔로 들어 올리기는 3%p 하락했고 너트 조립은 100번 시도해 9번만 성공했다.

### 이동 성공과 집기 성공의 차이

BEHAVIOR-1K의 1,000가지 일상 활동 중 연구팀이 선택한 과제는 두 가지다. Nav는 목표 근처까지 이동했는지, Task는 물체를 집는 단계까지 마쳤는지를 나타낸다. Human은 사람이 작성한 프로그램이다.

| 과제 | Human Nav | Human Task | CaP-Agent0 Nav | CaP-Agent0 Task | ASPIRE Nav | ASPIRE Task |
|---|---|---|---|---|---|---|
| 캔 집기 | 80% | 72% | 84% | 72% | 92% | 88% |
| 라디오 집기 | 88% | 36% | 80% | 56% | 100% | 88% |

라디오 앞까지 도달한 비율은 100%이고 라디오를 집은 비율은 88%다. 평가 배치가 25개이므로 25회 모두 접근했고 그중 22회에는 집기까지 마쳤다. 나머지 3회에서 집기에 실패한 원인은 이 표로 알 수 없다.

### 실행 엔진과 후보 탐색의 기여

구성 요소의 효과를 확인하기 위해 일부를 제외하거나 추가해 평가하는 실험을 ablation이라고 한다. 개정판 표 10과 11은 반복 디버깅에서 고친 프로그램과 추가 탐색을 거친 후보를 나눠 보고한다.

| 구성 | Pos 종합 | Task 종합 | 매크로 평균 |
|---|---|---|---|
| 예시 프로그램 15개만 제공 | 20% | 9% | 14% |
| 실행 엔진과 skill library 추가 | 62% | 61% | 62% |
| 탐색을 실행한 과제의 후보 성적 | 68% (18개 과제) | 59% (19개 과제) | 대상 과제가 다름 |
| 최종 ASPIRE | 77% | 67% | 72% |

![[assets/lu-2026-aspire-agentic-skills-discovery-for/fig06.png]]
*Figure 6. 왼쪽 두 그래프에서 가장 넓은 연두색 부분이 실행 엔진과 라이브러리를 적용한 증가분이다. 오른쪽은 어려운 과제에서 탐색을 반복한 결과다(6월 보고서, 11쪽, 개정판 그림 7).*

기본 구성에 반복 디버깅과 스킬 참조를 추가했을 때 평균이 48%p 올랐다. 다음으로 과제별 후보 선택을 허용하자 10%p 더 올랐다. 첫 번째 차이에는 실행 기록을 읽고 코드를 고치는 과정과 스킬을 참조하는 효과가 함께 들어 있다.

과제군별로 보면 Object의 위치 교란은 예제만 제공했을 때 24%에서 반복 디버깅만으로 98%까지 올라 추가 탐색을 생략했다. 반면 Spatial의 위치 교란에서는 9%에서 42%로 올랐고 추가 탐색을 거쳐 51%에 도달했다.

추가 탐색은 일부 과제에서만 실행했다. 위치 교란 18개와 지시문 교란 19개에서 얻은 후보 성적을 전체 평균과 직접 비교하면 대상이 달라진다. 연구팀은 별도의 검증용 seed 66~80에서 수정한 프로그램과 탐색 후보 중 나은 것을 고른 뒤 seed 1~50에서 평가했다.

### 탐색 회차별 상승과 하락

| 조건 | 과제 | 0회차 | 1회차 | 2회차 | 3회차 | 4회차 |
|---|---|---|---|---|---|---|
| Goal 위치 | Bowl → plate | 62% | 60% | 60% | 18% | 86% |
| Goal 위치 | Wine bottle → rack | 40% | 76% | 74% | | |
| Goal 위치 | Bowl → stove | 62% | 82% | | | |
| Goal 지시문 | Push plate → stove | 0% | 80% | | | |
| Spatial 위치 | Bowl on cabinet → plate | 16% | 38% | 38% | 46% | 30% |
| Spatial 위치 | Bowl next to cookie → plate | 16% | 20% | 4% | 4% | 40% |
| Spatial 지시문 | Bowl on cookie → plate | 26% | 4% | 70% | | |
| Spatial 지시문 | Bowl on ramekin → plate | 2% | 0% | 22% | 36% | 18% |

개정판 표 12의 각 칸은 해당 회차에서 선택한 후보의 평가용 배치 성공률이다. 빈칸은 탐색을 일찍 종료한 경우다. 그릇을 접시로 옮기는 첫 과제는 3회차 18%에서 4회차 86%로 상승하지만 찬장 위 그릇 과제는 같은 구간에서 46%에서 30%로 하락한다.

탐색 중에 프로그램을 선별할 때 쓰는 배치와 표에 기록한 점수를 잰 배치가 다르다. 따라서 디버깅 과정에서 최고 점수를 갱신해도 평가용 배치에서는 점수가 떨어질 수 있다.

## 경험을 다른 과제에 적용한 결과

### 새 과제에서 코드를 고칠 수 없을 때

long-horizon은 여러 단계를 순서대로 마쳐야 성공하는 과제를 뜻한다. 예를 들어 컵을 전자레인지에 두고 문을 닫으려면 컵이 문에 걸리지 않도록 처음부터 방향을 정해야 한다. 이런 과제에서 이전에 배운 스킬만으로 첫 프로그램을 얼마나 잘 작성하는지 평가했다.

연구팀은 LIBERO-90에서 서로 다른 수의 과제를 푼 시점에 라이브러리를 저장했다. 아래 N은 **스킬을 모은 원 과제 수**다. Opus 4.6은 평가 과제마다 프로그램을 한 번 만들며 추가 디버깅과 재시도, 과제별 라이브러리 갱신을 하지 않는다. 논문에서 말하는 zero-shot 전이 조건이다.

![[assets/lu-2026-aspire-agentic-skills-discovery-for/fig05.png]]
*Figure 5. 왼쪽은 원 과제 90개에서 모은 스킬로 다른 방법과 비교한 결과다. 오른쪽에서는 원 과제가 늘수록 위치 교란과 지시문 교란의 평균 성공률이 모두 오른다(6월 보고서, 9쪽).*

| 방법 | Pos | Task | 종합 |
|---|---|---|---|
| OpenVLA | 0% | 0% | 0% |
| π₀ | 0% | 0% | 0% |
| π₀.₅ | 8% | 1% | 5% |
| CaP-Agent0 | 5.2% | 2.4% | 3.8% |
| ASPIRE (N=0) | 0% | 9.4% | 4.7% |
| ASPIRE (N=25) | 5.6% | 21.8% | 13.7% |
| ASPIRE (N=50) | 13.8% | 29.2% | 21.5% |
| ASPIRE (N=90) | 22.6% | 38.3% | 30.5% |

같은 모델에서 원 과제 90개를 경험한 경우와 빈 라이브러리로 시작한 경우의 차이는 25.8%p다. 그러나 라이브러리를 키웠을 때 모든 과제의 성적이 오르지는 않는다. 다음 표는 개정판 표 9에 나온 과제별 추이다.

| 과제 | Pos N=0 | N=25 | N=50 | N=90 | Task N=0 | N=25 | N=50 | N=90 |
|---|---|---|---|---|---|---|---|---|
| Stove + moka pot | 0% | 30% | 84% | 100% | 0% | 2% | 68% | 26% |
| Bowl in drawer | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| Mug in microwave | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| Both mokas on stove | 0% | 0% | 0% | 0% | 0% | 0% | 84% | 100% |
| Soup + cream cheese | 0% | 12% | 2% | 0% | 0% | 68% | 60% | 70% |
| Soup + tomato sauce | 0% | 14% | 20% | 0% | 78% | 68% | 2% | 70% |
| Cream cheese + butter | 0% | 0% | 6% | 94% | 0% | 0% | 34% | 86% |
| Mug on two plates | 0% | 0% | 16% | 32% | 16% | 28% | 8% | 0% |
| Mug + pudding | 0% | 0% | 6% | 0% | 0% | 0% | 8% | 4% |
| Book in caddy | 0% | 0% | 4% | 0% | 0% | 52% | 28% | 26% |
| 평균 | 0% | 6% | 14% | 23% | 9% | 22% | 29% | 38% |

화구와 모카포트를 함께 다루는 과제에서 지시문을 바꾸면 N=50의 68%가 N=90에서 26%로 떨어진다. 그릇을 서랍에 두기와 머그잔을 전자레인지에 두기는 두 조건에서 계속 0%였다. 왜 개별 과제의 점수가 내려갔는지는 이 실험만으로 확정하기 어렵다.

### 추가 디버깅을 허용했을 때

연구팀은 같은 Opus 4.6으로 새 과제의 실패 기록을 보며 프로그램을 고칠 수도 있게 했다. 이때 여러 후보를 비교하는 탐색은 생략했다. 개정판 표 24는 앞선 zero-shot 실험과 비교해 무엇이 달라졌는지 보여준다.

| 과제 | 위치 교란에서 디버깅 전후 | 지시문 교란에서 디버깅 전후 |
|---|---|---|
| 전자레인지에 머그잔을 두고 문 닫기 | 0% → 54% | 0% → 14% |
| 화구 손잡이와 모카포트 조작 | 100% → 100% | 26% → 68% |
| 그릇이나 병을 서랍에 두고 닫기 | 0% → 0% | 0% → 0% |
| Long 평균 | 22.6% → 43.2% | 38.3% → 52.0% |

머그잔 사례에서 스킬만 참고할 때는 한 번도 성공하지 못했지만 실제로 실패한 장면을 본 뒤에는 코드를 고쳐 일부 배치에서 성공했다. 같은 방식으로 서랍 과제를 수정해도 두 조건 모두 성공하지 못했다.

### 나중에 배운 스킬로 초기 과제를 다시 풀 때

coordinator가 과제를 순서대로 배정하는 실험에서는 먼저 시도한 과제일수록 참고할 스킬이 적다. 개정판 2.4절은 모든 과제를 시도한 뒤 초기 점수가 낮은 과제를 골라 완성된 라이브러리로 한 번 더 디버깅하는 절차를 backward skill transfer라고 부른다.

아래는 Opus 5로 Long 과제 20개 중 5개를 다시 푼 결과다. 각 과제의 처음과 마지막 프로그램을 동일한 평가용 배치 50개에서 비교했다.

| 다시 시도한 과제 | 처음 | 다시 고친 뒤 |
|---|---|---|
| 수프와 소스를 바구니에 담기 | 74% | 94% |
| 그릇을 서랍에 두고 닫기 | 0% | 52% |
| 머그잔을 전자레인지에 두고 닫기 | 0% | 0% |
| 병을 서랍에 두고 닫기 | 0% | 72% |
| 빨간 머그잔과 푸딩 배치하기 | 78% | 86% |

다섯 과제 중 네 개에서 성공 횟수가 늘었다. 나머지 15개까지 포함한 전체 성공 횟수는 1,000회 중 746회에서 822회로 늘어 7.6%p 개선됐다. 이 실험에서는 누적된 스킬과 추가 디버깅 기회가 함께 주어졌다.

## 모델 선택과 비용

### 같은 10개 과제에서 비교한 비용

개정판 그림 8은 LIBERO-Pro Goal에서 물체 위치를 바꾼 10개 과제로 코딩 모델 12종을 비교한다. 빈 라이브러리로 시작해 반복 디버깅만 허용하고 과제당 별도 배치 50개에서 평가했다. 비용은 논문 작성 시점의 공개 API 가격으로 추산한 과제당 평균이다.

![[assets/lu-2026-aspire-agentic-skills-discovery-for-v2/fig08.png]]
*Figure 8. 가로축은 과제당 비용을 로그 눈금으로 표시하고 세로축은 성공률을 표시한다. 초록색 선은 같은 비용 이하에서 더 높은 성공률을 얻기 어려운 모델들을 잇는다(개정판, 14쪽).*

| 모델 | 성공률 | 과제당 API 비용 | 과제당 평균 시간 |
|---|---|---|---|
| GPT-6 Luna | 14.8% | 0.83달러 | 47분 |
| Claude Haiku 5.5 | 68.0% | 3.97달러 | 54분 |
| GPT-6 Sol | 59.2% | 7.64달러 | 42분 |
| GPT-6.1 Sol | 88.0% | 9.52달러 | 49분 |
| Claude Sonnet 5.5 | 98.8% | 12.11달러 | 56분 |
| Claude Opus 5.5 | 99.2% | 18.29달러 | 51분 |
| Claude Opus 4.6 | 55.6% | 23.58달러 | 61분 |
| GPT-6 Astra | 94.4% | 35.37달러 | 31분 |
| Qwen 3.8 Max | 56.0% | 39.82달러 | 103분 |
| Claude Fable 5.1 | 96.6% | 42.24달러 | 68분 |
| Kimi K3 | 78.4% | 58.19달러 | 139분 |
| Claude Opus 5 | 90.6% | 59.72달러 | 76분 |

예를 들어 Sonnet 5.5와 Opus 5.5는 반올림하면 모두 99%다. 표 18의 소수점 한 자리까지 보면 Opus 5.5가 0.4%p 높고 과제당 6.18달러가 더 든다. 시간은 Astra가 평균 31분으로 가장 짧았다.

### 과제 사이에 스킬을 공유한 실험

그림 9에서는 같은 과제군에서 스킬을 이어 쓴다. 따라서 같은 Goal 위치 교란이라도 Opus 5.5의 성공률은 앞의 빈 라이브러리 실험에서 99.2%, 여기서는 추가 탐색 전 97.0%다. 서로 다른 실행에서 얻은 두 점수만으로 스킬 공유가 미친 영향을 분리할 수는 없다.

![[assets/lu-2026-aspire-agentic-skills-discovery-for-v2/fig09.png]]
*Figure 9. 왼쪽 네 묶음은 위치 교란, 오른쪽 네 묶음은 지시문 교란이다. 막대의 빗금 부분은 후보 탐색으로 더 얻은 성공률이다(개정판, 14쪽).*

| 모델 | 단기 60개 성공률 | 과제당 비용 | Long 20개 성공률 | 과제당 비용 |
|---|---|---|---|---|
| Claude Opus 5 | 96.4% | 32.1달러 | 82.2% | 60.3달러 |
| GPT-6 Astra | 97.8% | 12.9달러 | 87.9% | 33.6달러 |
| Claude Opus 5.5 | 98.9% | 10.8달러 | 97.9% | 17.0달러 |

개정판 표 21과 23에서 추가 탐색 전 Opus 5.5의 두 평균을 과제 수로 가중하면 약 98.65%다. 논문 초록은 이를 99%로 표기한다. 앞서 나온 72%는 Opus 4.6으로 단기 60개에 추가 탐색까지 적용한 결과다. 두 수치에는 모델과 과제 범위, 탐색 조건의 차이가 함께 반영돼 있다.

Opus 5.5는 Robosuite 일곱 과제와 BEHAVIOR-1K 두 과제에서도 100%를 기록했다(개정판 표 3과 17). 프로젝트 사이트의 기본 결과 설명에는 BEHAVIOR-1K에서 이 모델을 평가하지 않았다는 문구가 있고 일부 그래프 설명에는 LIBERO-Pro 160개라고 적혀 있다. 이 문서에서는 과제와 조건별 결과를 확인할 수 있는 논문 표를 기준으로 삼았다.

## 실제 로봇에서 확인한 두 가지 효과

### 시뮬레이션 경험을 양팔 로봇으로 옮기기

embodiment는 로봇의 물리적 형태와 그에 따른 제어 구성을 뜻한다. 연구팀은 Franka 기반 시뮬레이션에서 찾은 스킬을 실제 양팔 YAM을 다루는 코딩 에이전트에 제공했다. 형태와 API가 다르므로 실제 로봇의 카메라와 보정값에 맞춰 다시 프로그램을 작성하고 시험해야 한다.

이 실험에서는 Codex의 GPT-5.5를 reasoning-xhigh 설정으로 사용했다. 시뮬레이션에서 익힌 스킬을 참고할 때와 참고하지 않을 때를 비교해 첫 성공까지 사용한 토큰을 세고, 완성한 코드의 성능을 별도 시험 20회에서 측정했다.

![[assets/lu-2026-aspire-agentic-skills-discovery-for/tab01.png]]
*Table 1. 각 쌍에서 왼쪽은 스킬을 제공하지 않은 경우, 오른쪽은 제공한 경우다. M은 토큰 100만 개를 뜻하며 마지막 두 열은 별도 평가에서 성공한 횟수다(6월 보고서, 10쪽, 개정판 11쪽).*

| 과제 | 출력 토큰 변화 | 총 토큰 변화 | 20회 중 성공 횟수 |
|---|---|---|---|
| 그릇을 접시에 놓기 | 5만 → 4만 개 | 865만 → 511만 개 | 20회 → 20회 |
| 캔 들기 | 18만 → 3만 개 | 6,194만 → 658만 개 | 13회 → 19회 |
| 서랍 열고 밀기 | 133만 → 36만 개 | 3억 3,492만 → 8,167만 개 | 0회 → 11회 |

그릇은 두 프로그램 모두 매번 성공했지만 스킬을 참고했을 때 총 토큰이 약 41% 줄었다. 캔 들기는 총 토큰이 약 89% 줄면서 성공률도 65%에서 95%로 올랐다. 서랍에서는 스킬을 제공하지 않은 쪽이 첫 성공 전에 예산을 모두 썼으므로 3억 3,492만 개는 예산 소진 시점의 사용량이다.

### 명령이 끝난 뒤 실제 결과 확인하기

실제 로봇과 계속 상호작용하는 실험에서 에이전트는 다음 동작을 선택하고 결과를 판단하는 System 2 역할을 맡는다. MCP는 에이전트가 로봇의 기능을 호출하고 응답을 받는 통신 규약이다. 카메라와 로봇 팔의 연결은 에이전트와 별도로 실행되는 서비스가 유지한다.

![[assets/lu-2026-aspire-agentic-skills-discovery-for-v2/fig17.png]]
*Figure 17. 위쪽 실선을 왼쪽에서 오른쪽으로 따라가면 명령이 YAM에 도달한다. 아래 점선은 실행 결과가 돌아와 에이전트의 다음 판단에 쓰이는 경로다(개정판, 28쪽).*

프로젝트 사이트의 CaP Tool Usage와 논문 부록 D를 함께 보면 함수 호출이 성공한 뒤에도 카메라가 필요한 이유를 알 수 있다. 그리퍼가 목표 각도에 도달해도 물체가 손가락 사이에서 미끄러질 수 있기 때문이다.

| 단계 | 확인할 정보 | 예시 |
|---|---|---|
| 장면 확인 | 카메라 영상과 물체 위치가 현재 장면을 반영하는가 | `observe`, `cap_localize_object` |
| 실행 확인 | 명령이 끝났고 측정한 팔과 그리퍼 상태가 목표에 도달했는가 | 반환 상태와 오류, `cap_get_robot_state` |
| 결과 확인 | 물체가 의도한 대로 움직였는가 | 큐브의 색 스티커 위치와 층 정렬을 확인 |

### 루빅스 큐브 한 면을 돌리는 비용

큐브 실험은 한 세션 안에서 실제 로봇이 새 스킬을 익히는 과정을 보여준다. GPT-6 Astra는 카메라로 각 면의 색을 파악하고 필요하면 기호 기반 풀이기로 회전 순서를 구한다. 로봇은 그 순서에 맞춰 아래 두 층을 고정하고 한 층만 움직인 뒤 층이 다시 맞았는지 확인해야 한다.

![[assets/lu-2026-aspire-agentic-skills-discovery-for-v2/fig06.png]]
*Figure 6. 왼쪽은 그리퍼 위치 맞추기부터 한 층 회전과 정렬, 손 떼기까지의 순서다. 오른쪽 막대는 회전당 토큰, 검은 선은 회전당 시간이다(개정판, 11쪽).*

| 시도 | 결과 | 전체 시간 | 완료한 면 회전 | 회전당 시간 | 회전당 토큰 |
|---|---|---|---|---|---|
| 1회차 | 미완료 | 50분 54초 | 3회 | 16분 58초 | 1,127만 개 |
| 2회차 | 성공 | 39분 | 5회 | 7분 48초 | 556만 개 |
| 3회차 | 성공 | 77분 10초 | 25회 | 3분 5초 | 201만 개 |

세 번째 시도는 두 번째보다 전체 시간이 길지만 완료한 회전 수가 다섯 배다. 77분 10초를 25회로 나누면 회전당 약 3분 5초가 된다. 논문은 반 바퀴도 한 번으로 세고 큐브 전체의 방향만 바꾸는 동작은 횟수에서 제외했다.

시간과 토큰에는 실패 후 복구와 컨텍스트 정리에 든 비용까지 포함한다. 공개 API 가격으로 추산한 회전당 비용은 첫 시도 16.85달러에서 마지막 시도 2.89달러로 줄었다. 사람이 초기 지침을 제공하고 매회 큐브를 섞어 장면을 초기화했으며 세 번 모두 같은 세션에서 진행했다.

![[assets/lu-2026-aspire-agentic-skills-discovery-for-v2/fig18.png]]
*Figure 18. 위에서부터 병뚜껑 열기, 알약을 담고 뚜껑 덮기, 컵을 뒤집어 쌓기, 큐브 조작 장면이다(개정판, 29쪽).*

README는 위 세 가지 추가 조작 절차가 시연 세션을 바탕으로 작성됐다고 밝힌다. 병뚜껑이 입구에 자리 잡은 상태와 끝까지 단단히 조인 상태는 사진 한 장으로 구분하기 어렵다. 이 시연은 가능한 동작을 보여주며 별도의 반복 평가 성공률은 공개하지 않는다.

## 프로젝트와 저장소 활용법

### 영상에서 수정한 코드를 찾는 순서

[공식 사이트](https://research.nvidia.com/labs/gear/aspire/)의 Task Gallery에는 실제 로봇 사례와 함께 수정 전후를 비교할 수 있는 과제가 있다. 비교 영상 위에 포인터를 올리면 초기 프로그램과 수정 코드가 표시된다. 먼저 실패한 시점에 물체가 움직였는지 살펴본 다음 두 코드에서 접근 위치나 동작 순서가 달라진 줄을 확인하면 된다.

Skill Library Gallery에서는 비슷한 실패에 쓰는 스킬을 묶어 볼 수 있다. 수집 당시 Task Gallery의 필터에는 94개 항목이 표시됐고 스킬 갤러리는 150개 이상 과제에서 모은 스킬 90개 이상을 소개했다. 갤러리의 예시 수와 논문의 평가 과제 수는 집계 대상이 다르다.

### 재현하려는 실험에 맞는 경로

[NVlabs/ASPIRE README](https://github.com/NVlabs/ASPIRE#quick-start)는 2026년 10월 공개한 v1.0과 이전 v0.1의 문서를 함께 연결한다. 처음 제시하는 예시는 `libero_goal_swap`의 10개 과제다. 이 예시의 실행 범위와 80개 조건 전체를 구분해야 한다.

| 목적 | 시작할 문서 또는 디렉터리 | 확인할 내용 |
|---|---|---|
| 시뮬레이션 준비 | [호스트 설정](https://github.com/NVlabs/ASPIRE/blob/main/docs/host-setup.md), [LIBERO-Pro 안내](https://github.com/NVlabs/ASPIRE/blob/main/docs/libero-pro.md) | CUDA, uv, SAM3 가중치 접근 권한과 Hugging Face 인증 |
| 제어 코드 수정 | [iterative-debugging](https://github.com/NVlabs/ASPIRE/blob/main/.claude/skills/iterative-debugging/SKILL.md) | 과제별 코드와 실패 기록, 스킬 제안과 검증 |
| 이동 후 집기 | [BEHAVIOR 전용 절차](https://github.com/NVlabs/ASPIRE/blob/main/.claude/skills/iterative-debugging/behavior/SKILL.md) | 실행 중 코드 블록을 생성하는 방식 |
| 후보 탐색 | [evosearch](https://github.com/NVlabs/ASPIRE/blob/main/.claude/skills/evosearch/SKILL.md) | LIBERO-Pro와 Robosuite에서 여러 후보 비교 |
| 전이와 라이브러리 크기 | [v0.1의 LIBERO 문서](https://github.com/NVlabs/ASPIRE/tree/v0.1/aspire/sim/.claude/libero) | 새 과제의 추가 수정 허용 여부와 원 과제 수 |
| 실제 양팔 로봇 | [System 2 운영 문서](https://github.com/NVlabs/ASPIRE/blob/main/docs/system2.md) | 보정한 YAM 환경과 과제별 스킬, 별도 운영자 승인 |

개정판 부록 G에서 `src/cap_harness/`는 로봇 API와 실행기, 환경별 연결 코드와 평가기를 담는다. Claude Code와 Codex의 시작 경로는 각각 `.claude/skills/`와 `.codex/skills/`다. 반복 디버깅에서 발견한 스킬 문서는 `.claude/skills/iterative-debugging/skills/`에 분류해 저장한다.

| 저장소 파일 | 실험에서 맡은 역할 |
|---|---|
| `main-agent-prompt.md` | 과제를 배정하고 보고를 받는 coordinator의 지침 |
| `subagent-prompt.md` | actor가 사용할 API의 범위와 디버깅 순서 |
| `verifier-prompt.md` | 반복 디버깅에서 제안된 스킬을 별도로 재현하는 절차 |
| `run_validation.py` | 평가용으로 분리한 초기 배치에서 프로그램을 실행하는 절차 |

### 평가 정보와 실제 장비의 분리

6월 보고서 부록 E의 실험에서는 카메라로 얻을 수 있는 정보만 사용하도록 제한했다. 시뮬레이터 내부의 정답 좌표인 `sim.data.body_xpos`를 읽거나 자산 파일에서 성공 조건을 알아내면 평가가 무효가 된다. 이 제약을 두면 에이전트가 위치를 잘못 찾은 경우에도 검출 결과를 스스로 진단해야 한다.

당시 디버깅 절차에서는 seed마다 재생을 세 번으로 제한하고 해결하지 못하면 `BLOCKED.md`에 기록했다. 여러 배치에 적용할 `fix_code.py`를 확정한 뒤에만 평가용 배치를 한 번 실행했다. 이 파일명과 횟수는 6월 보고서의 세부 설정이며 현재 실험별 시작 경로는 위 표와 같다.

README는 실행 전에 필요한 GPU와 서비스, 인증 요건, 예상 시간, seed 분할과 출력 경로를 보고하도록 한다. 생성한 Python은 모듈을 자유롭게 불러올 수 있으며 실행 감시 프로세스는 샌드박스 기능을 제공하지 않는다. 준비 단계에서 필요한 인증 정보와 민감한 파일을 실행 환경에서 분리하고 네트워크를 제한하며 시뮬레이션 에이전트의 물리 장비 접근을 차단해야 한다. README의 실제 로봇 작업에는 별도의 운영자 승인이 필요하다.

프로젝트 소유 코드에는 Apache-2.0이 적용된다. 외부 구성 요소는 원래의 라이선스 조건을 따르므로 전체 환경을 재배포할 때는 저장소의 [NOTICE](https://github.com/NVlabs/ASPIRE/blob/main/NOTICE)도 확인해야 한다.

## 한계

- **실제 환경의 자율성**은 사람이 장면을 준비하고 초기화한 범위에서 검증했다. 장기 운용에는 성공 판정과 안전 감시, 보정 유지가 필요하다.
- 모델과 실행에 따라 결과가 달라진다. 개정판 표 25에서 Opus 4.6으로 Goal 위치 교란을 독립적으로 세 번 시험한 평균은 62.8%, 67.4%, 59.2%였다. 가운데 서랍을 여는 한 과제는 0%, 100%, 0%로 변동했다.
- 프로그램으로 표현할 수 있는 동작은 미리 제공한 API에 달려 있다. 새로운 센서나 제어 방식이 필요하면 사람이 기능을 확장해야 할 수 있다.
- 스킬은 등록 시 한 번 검증한다. 이후 환경이 달라져도 자동으로 재검증하지 않으므로 중복되거나 현재 장면에 맞지 않는 스킬을 가려낼 방법이 필요하다.
- 표 20에서 Opus 5.5는 단기 60개 과제의 추가 탐색 전에도 시뮬레이션을 10,555회 실행하고 모델을 7,896회 호출했다. 프로그램을 얻기까지 드는 연산 비용과 완성된 프로그램의 성공률은 따로 평가해야 한다.

## 핵심 용어

| 용어 | 뜻 |
|---|---|
| ASPIRE | Agentic Skill Programming through Iterative Robot Exploration의 약자 |
| multimodal trace | 한 번의 함수 호출에 입력과 반환값, 영상과 진단 정보를 연결한 기록 |
| skill library | 적용 조건과 수정 방법, 출처를 담은 스킬을 모아 다음 과제에 제공하는 저장소 |
| verifier | 다른 에이전트가 제안한 수정법으로 원 과제의 성공을 재현하는 에이전트 |
| evolutionary search | 여러 프로그램을 시험하고 좋은 후보와 남은 실패를 참조해 다음 후보를 만드는 절차 |
| backward skill transfer | 뒤에 배운 스킬로 먼저 시도했던 과제를 다시 푸는 절차 |

## 관련 페이지

- [[physical-ai/li-2026-roboclaw-an-agentic-framework-for|RoboClaw]]에서 에이전트가 수집한 경험을 policy 학습에 사용하는 과정을 비교할 수 있다.
- [[physical-ai/kim-2024-openvla-an-open-source-vision-language-action-model|OpenVLA]], [[physical-ai/black-2024-pi0-a-vision-language-action-flow-model|π₀]], [[physical-ai/black-2025-pi05-a-vision-language-action-model-with|π₀.₅]]는 LIBERO-Pro의 비교 모델이다.
- [[physical-ai/brohan-2023-rt-2-vision-language-action-models-transfer-web|RT-2]]와 [[physical-ai/kawaharazuka-2025-vision-language-action-models-for-robotics|VLA 서베이]]는 영상과 언어에서 로봇 명령을 생성하는 방법을 다룬다.
- [[physical-ai/zhao-2023-learning-fine-grained-bimanual-manipulation|ACT와 ALOHA]]는 양팔 조작을 시연 데이터로 학습하는 과정을 설명한다.
- [[physical-ai/nasiriany-2024-robocasa-large-scale-simulation-of-everyday|RoboCasa]]는 여러 단계에 걸친 가사 과제를 평가하는 다른 시뮬레이션 환경이다.
- [[overviews/glossary-physical-ai|Physical AI 용어집]]에서 로봇 제어와 평가 용어를 확인할 수 있다.
