---
title: "The Harness: One Agent Harness for Anything that Acts"
type: paper
year: 2026
category: physical-ai
raw_path: raw/papers/xu-2026-the-harness-one-agent-harness.pdf
raw_filename: "xu-2026-the-harness-one-agent-harness.pdf"
source_collection: external
authors: "Sihan Xu, Zilin Wang, Hui Shen, Zhengjie Xu, Weiyang Jin, Yuwei Niu, Ye Li, Jiechen Zhang, Yinpei Dai, Yunhao Luo, Wenhao Chai, Xuweiyi Chen, Ziwei Liu, Stella X. Yu"
arxiv_id: "2612.39739"
url: "https://arxiv.org/abs/2612.39739v1"
tags: [physical-ai, manipulation, vla, safety]
figures:
  - id: fig01
    label: Figure 1
    kind: figure
    file: assets/xu-2026-the-harness-one-agent-harness/fig01.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/fig01.png
    caption: "설정으로 고정하는 모델과 안전 규칙, 에이전트가 작성하는 프로그램과 제어기"
    page: 2
    bbox_norm: [0.1094,0.0871,0.8907,0.3868]
    strategy: caption-region
    curated: true
  - id: fig02
    label: Figure 2
    kind: figure
    file: assets/xu-2026-the-harness-one-agent-harness/fig02.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/fig02.png
    caption: "네 가지 제어 방식에서 언어 모델이 개입하는 시점과 결정 주체"
    page: 3
    bbox_norm: [0.1094,0.0871,0.8907,0.3274]
    strategy: caption-region
    curated: true
  - id: fig03
    label: Figure 3
    kind: figure
    file: assets/xu-2026-the-harness-one-agent-harness/fig03.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/fig03.png
    caption: "숫자 타일 네 개로 8510을 만드는 두 번의 모델 호출과 로봇 실행 시간"
    page: 7
    bbox_norm: [0.1948,0.0872,0.8052,0.5315]
    strategy: caption-region
    curated: true
  - id: fig04
    label: Figure 4
    kind: figure
    file: assets/xu-2026-the-harness-one-agent-harness/fig04.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/fig04.png
    caption: "연보라색 삽을 집는 과정에서 카메라 영상과 프로그램 반환값을 함께 보여 주는 화면"
    page: 9
    bbox_norm: [0.1094,0.0871,0.8906,0.4141]
    strategy: caption-region
    curated: true
  - id: fig05
    label: Figure 5
    kind: figure
    file: assets/xu-2026-the-harness-one-agent-harness/fig05.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/fig05.png
    caption: "양팔 조작과 데스크톱 작업, 게임을 시간순으로 나열한 실행 장면"
    page: 10
    bbox_norm: [0.1094,0.0871,0.8907,0.4869]
    strategy: caption-region
    curated: true
  - id: fig06
    label: Figure 6
    kind: figure
    file: assets/xu-2026-the-harness-one-agent-harness/fig06.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/fig06.png
    caption: "RoboDojo 점수 비교에서 별표로 구분한 Max의 평가 범위"
    page: 12
    bbox_norm: [0.109,0.0868,0.891,0.3739]
    strategy: caption-region
    curated: true
  - id: fig07
    label: Figure 7
    kind: figure
    file: assets/xu-2026-the-harness-one-agent-harness/fig07.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/fig07.png
    caption: "Minecraft의 주요 진행 장면과 44분 56초에 시작한 화염구 회피"
    page: 13
    bbox_norm: [0.1092,0.5214,0.8903,0.8125]
    strategy: manual
    curated: true
  - id: fig08
    label: Figure 8
    kind: figure
    file: assets/xu-2026-the-harness-one-agent-harness/fig08.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/fig08.png
    caption: "연습 단계별로 추가한 위험 감지 조건과 대응 순서를 나타낸 참조 트리"
    page: 14
    bbox_norm: [0.109,0.6183,0.8908,0.8113]
    strategy: caption-region
    curated: true
  - id: fig09
    label: Figure 9
    kind: figure
    file: assets/xu-2026-the-harness-one-agent-harness/fig09.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/fig09.png
    caption: "모델과 서비스, 실행 환경을 공통 제어 구조에 연결하는 설정 파일"
    page: 37
    bbox_norm: [0.1931,0.3835,0.8069,0.562]
    strategy: caption-region
    curated: true
  - id: tab01
    label: Table 1
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tab01.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tab01.png
    caption: "Fast와 Max의 구성 및 평가 과제 수"
    page: 4
    bbox_norm: [0.109,0.2507,0.891,0.323]
    strategy: table-region
    curated: false
  - id: tab02
    label: Table 2
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tab02.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tab02.png
    caption: "기존 로봇과 컴퓨터 에이전트의 코드 작성, 학습한 스킬 호출, 즉시 대응 기능 비교"
    page: 4
    bbox_norm: [0.1092,0.5179,0.8903,0.841]
    strategy: manual
    curated: false
  - id: tab03
    label: Table 3
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tab03.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tab03.png
    caption: "로봇과 컴퓨터에서 달라지는 입력과 명령, 적용 범위와 거부 조건"
    page: 6
    bbox_norm: [0.1092,0.1271,0.8903,0.316]
    strategy: manual
    curated: true
  - id: tab04
    label: Table 4
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tab04.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tab04.png
    caption: "벤치마크별 점수와 성공률, 과제 한 번당 모델 호출 수와 비용"
    page: 11
    bbox_norm: [0.1092,0.7459,0.8903,0.8659]
    strategy: manual
    curated: true
  - id: tab05
    label: Table 5
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tab05.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tab05.png
    caption: "Open을 제외한 네 영역에서 Fast와 Max 및 사람이 기록한 점수와 성공률"
    page: 12
    bbox_norm: [0.1092,0.55,0.8903,0.7139]
    strategy: manual
    curated: true
  - id: tab06
    label: Table 6
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tab06.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tab06.png
    caption: "Minecraft에서 도구를 제작한 시점부터 엔더 드래곤을 처치하기까지의 기록"
    page: 14
    bbox_norm: [0.109,0.1417,0.891,0.3101]
    strategy: table-region
    curated: false
  - id: tab07
    label: Table 7
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tab07.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tab07.png
    caption: "다섯 위험 상황에서 트리 구성에 따른 생존 횟수와 첫 대응 시간"
    page: 15
    bbox_norm: [0.1092,0.1413,0.8903,0.3017]
    strategy: manual
    curated: true
  - id: tab08
    label: Table 8
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tab08.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tab08.png
    caption: "프로그램 작성과 학습한 스킬 호출을 허용한 범위에 따른 성능"
    page: 16
    bbox_norm: [0.1092,0.1556,0.8903,0.2732]
    strategy: manual
    curated: true
  - id: tab09
    label: Table 9
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tab09.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tab09.png
    caption: "Fast의 언어 모델 또는 학습한 policy 하나를 교체한 결과"
    page: 17
    bbox_norm: [0.1092,0.1556,0.8903,0.3896]
    strategy: manual
    curated: true
  - id: tab10
    label: Table 10
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tab10.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tab10.png
    caption: "이전 실행에서 얻은 메모를 추가했을 때 초기 설정별 점수 변화"
    page: 18
    bbox_norm: [0.1092,0.1556,0.8903,0.3005]
    strategy: manual
    curated: true
  - id: tab11
    label: Table 11
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tab11.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tab11.png
    caption: "같은 양팔 로봇을 제어하는 Fast와 Max의 모델 구성과 호출 제한"
    page: 24
    bbox_norm: [0.1092,0.1413,0.8903,0.3932]
    strategy: manual
    curated: true
  - id: tab12
    label: Table 12
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tab12.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tab12.png
    caption: "Fast 구성 요소별 실험에서 바꾼 설정 파일과 항목"
    page: 25
    bbox_norm: [0.1092,0.1413,0.8903,0.4419]
    strategy: manual
    curated: false
  - id: tab13
    label: Table 13
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tab13.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tab13.png
    caption: "그리퍼 하강 실험에서 정지 조건 유무에 따른 소요 시간과 관절 오차"
    page: 26
    bbox_norm: [0.1092,0.3373,0.8903,0.5725]
    strategy: manual
    curated: true
  - id: tab14
    label: Table 14
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tab14.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tab14.png
    caption: "RoboDojo 전체 평가의 모델별 점수와 성공률 및 비용"
    page: 29
    bbox_norm: [0.1092,0.0891,0.682,0.7388]
    strategy: manual
    curated: false
  - id: tab15
    label: Table 15
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tab15.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tab15.png
    caption: "Simate-beta 단독 실행과 Fast의 다섯 영역별 점수 차이"
    page: 29
    bbox_norm: [0.1092,0.7911,0.8903,0.8766]
    strategy: manual
    curated: true
  - id: tab16
    label: Table 16
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tab16.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tab16.png
    caption: "Fast와 비교 모델의 과제별 점수 및 Open 첫 과제"
    page: 30
    bbox_norm: [0.1092,0.2874,0.7543,0.8754]
    strategy: manual
    curated: false
  - id: tabc16
    label: Table 16 continued
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tabc16.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tabc16.png
    caption: "Open 나머지 일곱 과제에서 Fast와 비교 모델의 점수"
    page: 31
    bbox_norm: [0.1092,0.0891,0.7543,0.2411]
    strategy: manual
    curated: false
  - id: tab17
    label: Table 17
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tab17.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tab17.png
    caption: "Simate-beta와 Fast의 과제별 점수 비교 전반부"
    page: 31
    bbox_norm: [0.1092,0.3088,0.7929,0.8754]
    strategy: manual
    curated: false
  - id: tabc17
    label: Table 17 continued
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tabc17.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tabc17.png
    caption: "Memory 후반과 Open에서 Simate-beta와 Fast의 과제별 점수"
    page: 32
    bbox_norm: [0.1092,0.0891,0.7929,0.3457]
    strategy: manual
    curated: false
  - id: tab18
    label: Table 18
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tab18.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tab18.png
    caption: "일반화 과제 12개에서 표준 배치와 무작위 배치에 따른 Max 성능 차이"
    page: 32
    bbox_norm: [0.1092,0.4134,0.5644,0.6497]
    strategy: manual
    curated: true
  - id: tab19
    label: Table 19
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tab19.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tab19.png
    caption: "Max의 과제별 성공률과 점수 중 처음 여덟 과제"
    page: 32
    bbox_norm: [0.1092,0.7317,0.4956,0.8718]
    strategy: manual
    curated: false
  - id: tabc19
    label: Table 19 continued
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tabc19.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tabc19.png
    caption: "Max의 나머지 26개 과제 결과와 과제 평균 및 영역 평균"
    page: 33
    bbox_norm: [0.1092,0.0891,0.4956,0.5084]
    strategy: manual
    curated: false
  - id: tab20
    label: Table 20
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tab20.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tab20.png
    caption: "명령 거부 방식별 로봇 점수와 안전 검사 결과 및 데스크톱 차단 횟수"
    page: 34
    bbox_norm: [0.109,0.1468,0.891,0.3302]
    strategy: table-region
    curated: true
  - id: tab21
    label: Table 21
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tab21.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tab21.png
    caption: "모델과 환경을 추가할 때 필요한 파일 수와 코드 줄 수"
    page: 34
    bbox_norm: [0.1092,0.3765,0.8903,0.55]
    strategy: manual
    curated: false
  - id: tab22
    label: Table 22
    kind: table
    file: assets/xu-2026-the-harness-one-agent-harness/tab22.png
    raw: raw/papers/xu-2026-the-harness-one-agent-harness-figures/tab22.png
    caption: "OSWorld의 응용 프로그램별 결과와 개발용 및 평가용 과제 점수"
    page: 34
    bbox_norm: [0.1634,0.6248,0.8366,0.8935]
    strategy: table-region
    curated: true
---

## 한 줄 요약 (One-line Summary)

The Harness는 코딩 에이전트가 작업 절차와 즉시 대응할 조건을 작성하고, 실행 중에는 코드와 학습한 스킬이 처리하지 못한 문제를 언어 모델에 넘기는 제어 구조다.

## 1. 자료 정보 (Document Information)

| 항목 | 내용 |
|---|---|
| 제목 | The Harness: One Agent Harness for Anything that Acts |
| 저자 | Sihan Xu 외 13명, 앞의 다섯 명이 동등하게 기여 |
| 출처 | [arXiv 2612.39739v1](https://arxiv.org/pdf/2612.39739v1), 2026년 12월 23일, 37쪽 |
| 평가 환경 | RoboDojo 양팔 로봇 시뮬레이션, Ubuntu 가상 머신, Minecraft Java Edition |
| 공개 코드 | [논문에 기재된 저장소](https://github.com/EvolvingLMMs-Lab/the-harness) |
| 그림 출처 | 원문 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), 그림과 표 영역을 잘라 한글 설명을 붙였다 |

## 2. 주요 기여 (Key Contributions)

- harness는 모델이 읽을 상태와 실행할 수 있는 명령, 모델을 다시 부를 시점을 정하는 실행 환경이다. 저자들은 가중치를 고정한 모델과 harness를 한 쌍으로 정의한다.
- policy는 카메라 영상과 관절 위치 같은 입력을 받아 다음 동작을 정하는 함수다. 프로그램은 학습한 policy에도 실행 시간과 범위를 지정할 수 있다.
- 모델이 작성한 대응 조건과 실행 환경이 강제하는 명령 검사를 분리했다. 전자는 제어 주기마다 실행하고 후자는 명령 출처와 관계없이 적용한다.
- 저비용 기본 구성인 Fast에서 각 구성 요소의 영향을 조사했다. 로봇용 프로그램을 미리 준비한 Max의 결과는 별도로 보고했다.

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

### 실행과 종료 (3.1~3.3절, 6~8쪽)

실행 단위는 스킬과 인자, 최대 시간, 허용 범위, 종료 조건으로 구성한다. 실행이 끝나면 종료 사유와 실행 기록을 함께 반환한다. 프로그램이 등록한 함수가 먼저 처리하고 해결하지 못하면 현재 상태를 다시 측정해 언어 모델에 전달한다.

| 계층 | 입력과 역할 |
|---|---|
| 상위 | 지시문(instruction)과 최근 영상, 측정값, 이전 프로그램과 미해결 사건을 받아 Python 프로그램을 작성한다. |
| 하위 | 직접 계산하는 함수와 모델이 작성한 함수를 조합한다. 학습한 스킬이 필요하면 `run_policy`로 실행한다. |
| 반응 | `when`으로 정지 조건을 등록하고 `watch`로 범위 이탈을 감시한다. 제어기는 매 주기 20ms 안에 끝나야 하며 외부 입출력과 모델 호출을 금지한다. |
| 별도 명령 검사 | 다른 프로세스에서 고정 규칙을 적용해 명령을 그대로 통과시키거나 거부 사유를 반환한다. |

### 로봇의 첫 동작 (그림 3, 부록 B, G, H)

양팔 ARX-X5는 25Hz로 카메라 세 대의 RGB 영상과 관절 상태 14개를 제공한다. 두 구성 모두 깊이 영상과 과제 이름을 받지 않는다. Fast는 DeepSeek V4.1 Flash를 최대 30회 호출한다.

첫 동작에서 A 또는 C를 고르면 시작 자세에서 Simate-beta에 남은 시간을 넘긴다. 움직이기 시작한 뒤 5초간 정지하면 최초 실행을 중단하고, 아직 과제가 끝나지 않았으면 정지 검사를 해제한 채 같은 policy를 계속 실행한다. 인계 뒤 모델을 다시 부르지 않는다. B는 프로그램이 직접 제어한다.

그림 3에서는 숫자 8, 0, 1, 5를 읽고 8510을 만든 사례가 C로 표시된다. 반면 부록 G의 Fast 규칙은 가장 큰 수 만들기를 B에 배정한다. 그림의 시간 기록과 기본 설정의 분기 규칙을 구분해야 한다.

Max는 상세 지시문으로 미리 고정한 Python 프로그램을 선택한다. 외부 SAM 3가 물체 영역을 찾고 프로그램이 매번 상태를 확인하면서 관절을 제어한다. 평가 중 VLA와 언어 모델을 호출하지 않는다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

### 로봇과 데스크톱 (표 4, 5, 15, 17~19, 22)

RoboDojo의 Score는 중간 단계의 성취를 반영하는 reward 평균을 100점 척도로 환산한 값이다. SR은 성공률이다. 과제당 50회씩 실행하고 영역별 평균에 같은 가중치를 준다.

| 비교 | 결과 | 조건 |
|---|---|---|
| Simate-beta 단독과 Fast | 33.95점에서 39.59점, SR 27.96%에서 33.54% | 42개 전체, 단독은 공개 순위표, Fast는 시드 0 |
| Fast와 Max | 45.35점과 72.12점, SR 37.95%와 64.58% | Open 제외 34개, Max는 시드 3 |
| Max 일반화 | 표준 75.25점에서 무작위 59.90점, SR 70.00%에서 54.67% | 12개 과제에서 배치별 각 25회 |
| OSWorld | GUI-Owl 단독 46.4%, Fast 59.4% | 개발용 20개와 별도 평가용 341개를 합한 값 |
| OSWorld 2.1 | Fast가 표 4에서 9.6점, 표 8에서 11.7점 | 두 표의 차이를 본문에서 설명하지 않는다. |

Fast의 점수는 12개 과제에서 올랐고 30개는 같았다. 카드 숫자대로 버튼 누르기는 0.67점에서 88점, 수식 풀기는 0점에서 46점으로 올랐다. Max의 34개 과제 단순 평균은 71.44점과 성공률 63.8%로 영역 평균과 다르다.

Fast는 로봇에서 평균 3.3회, OSWorld에서 18.7회 언어 모델을 호출했다. 두 환경 모두 한 번 실행하는 데 평균 0.006달러를 썼다. 부록 P의 비용은 자체 서버의 GPU 시간을 제외한다. Max의 0.18달러는 별도 로컬 비용 추정치다.

### 구성 요소별 비교 (4.4~4.6절, 표 8~10, 부록 O)

ablation은 구성 요소를 제외하거나 교체해 결과가 어떻게 달라지는지 확인하는 실험이다. 로봇 여덟 과제에서 단독과 Fast는 전체 평가의 과제 평균이고, 고정 스킬 및 프로그램 단독 구성은 배치 0~7을 사용했다.

| 조건 | 로봇 점수 | OSWorld 성공률 |
|---|---:|---:|
| 학습한 policy 단독 | 41.6점 | 46.4% |
| 호출마다 고정 스킬 선택 | 28.2점 | 미측정 |
| 학습한 스킬 없이 프로그램 실행 | 10.7점 | 56.6% |
| Fast | 46.0점 | 59.4% |

- 언어 모델을 Grok 4.7과 Qwen3.5로 바꾼 결과는 각각 43.0점과 28.9점이다. 로봇용 G0.5는 단독 25.0점에서 결합 후 32.3점으로 올랐다.
- UI-TARS는 단독 28.6%에서 56.5%로 올랐다. Fast가 GUI-Owl을 호출한 경우는 361회 중 5회뿐이다.
- 개발 단계에서 후보 18개 중 토스터 삽입에 관한 메모 하나를 채택했다. 새 배치 20개에서 초기 지침을 줄인 구성은 25.4점에서 40.8점으로 올라 기본 구성 75.8점과의 격차를 31% 줄였다. 기본 구성에서 따로 만든 메모 두 개는 35개 배치에서 37.4점을 37.6점으로 바꿨다.

### 반응 시간과 안전 (4.3절, 4.7절, 부록 D, K, N)

기본 로봇 실험에서는 모델이 정지 조건을 작성하지 않았다. 별도 하강 시험에서는 직접 작성한 조건으로 9회 모두 접촉 후 두 주기 안에 정지했다. 조건이 없는 10회는 정지까지 중앙값으로 14주기가 더 걸렸다. 명령 50,049건을 검사한 시험에서 잘못 통과시키거나 유효한 명령을 바꾼 사례는 없었다.

Minecraft에서는 미리 연습한 트리로 새 시드 한 번에 46분 2초 만에 엔더 드래곤을 처치했다. 반응 지연 중앙값은 1ms, 모델 응답은 2.25초다. 별도 위험 시험 50회에서 빈 트리는 0회, 사람이 만든 트리는 23회, 연습하며 확장한 트리는 39회 생존했다. 용암에서는 세 구성 모두 10회 전부 실패했다.

## 5. 한계와 향후 과제 (Limitations and Future Work)

- 로봇은 시뮬레이션에서 평가했고 힘 센서가 없어 접촉력을 보장할 수 없다. 데스크톱의 명령 검사 밖에서 벌어지는 일은 가상 머신이 격리한다.
- Max는 Open 8개와 여러 시드의 평균이 없다. 과제별 프로그램 선택과 자체 조기 종료, 보정에 쓰는 사전 정보 때문에 Agent Track 규정 준수를 확인하지 못했다.
- Fast의 VLA는 RoboDojo 시연 데이터(demonstration)로 학습했다. 개발 경험을 사람이 규칙으로 미리 작성한 효과도 포함된다.
- 모델을 자주 다시 호출하면 긴 응답 지연이 남는다. 고정된 명령 검사를 통과한 제어기라도 과제 시간을 소진할 수 있다.

## 6. 관련 연구 (Related Work)

- [[physical-ai/lu-2026-aspire-agentic-skills-discovery-for|ASPIRE]]는 실행 실패를 바탕으로 스킬을 수정하고 다른 에이전트가 다시 검증한다.
- [[physical-ai/iovino-2024-comparison-between-behavior-trees-and|Behavior Tree와 FSM 비교]]는 반응 순서를 트리로 표현하는 방법을 다룬다.
- [[evaluations/xie-2024-osworld-benchmarking-multimodal-agents-for|OSWorld]]는 가상 머신에서 작업 결과를 직접 검사한다.

## 7. 용어집 (Glossary)

| 용어 | 뜻 |
|---|---|
| bounded execution | 특정 스킬을 정해진 시간과 범위에서 종료 조건까지 실행하는 단위 |
| event | 종료 이유와 수행 기록을 함께 전달하는 신호 |
| guard | 매 제어 주기에 조건을 검사해 정지나 대응을 요청하는 함수 |
| reject-only shield | 모든 명령을 원형 그대로 전달하거나 거부하는 고정 검사기 |
| Fast | 실행 중 언어 모델이 프로그램을 작성하는 기본 구성 |
| Max | 미리 고정한 스킬 프로그램으로 양팔 로봇을 제어하는 구성 |

## 8. 그림 후보 (Figure Candidates)

표 14의 수치와 열 제목은 29쪽에 모두 있다. 표 16, 17, 19는 두 쪽에 걸쳐 있어 이어지는 부분을 각각 별도 파일로 보관했다.

| id | page | caption | strategy | 추천 |
|---|---|---|---|---|
| fig01 | 2 | 설정으로 고정하는 모델과 안전 규칙, 에이전트가 작성하는 프로그램과 제어기 | caption-region | ★ wiki 권장 |
| fig02 | 3 | 네 가지 제어 방식에서 언어 모델이 개입하는 시점과 결정 주체 | caption-region | ★ wiki 권장 |
| fig03 | 7 | 숫자 타일 네 개로 8510을 만드는 두 번의 모델 호출과 로봇 실행 시간 | caption-region | ★ wiki 권장 |
| fig04 | 9 | 연보라색 삽을 집는 과정에서 카메라 영상과 프로그램 반환값을 함께 보여 주는 화면 | caption-region | ★ wiki 권장 |
| fig05 | 10 | 양팔 조작과 데스크톱 작업, 게임을 시간순으로 나열한 실행 장면 | caption-region | ★ wiki 권장 |
| fig06 | 12 | RoboDojo 점수 비교에서 별표로 구분한 Max의 평가 범위 | caption-region | ★ wiki 권장 |
| fig07 | 13 | Minecraft의 주요 진행 장면과 44분 56초에 시작한 화염구 회피 | manual | ★ wiki 권장 |
| fig08 | 14 | 연습 단계별로 추가한 위험 감지 조건과 대응 순서를 나타낸 참조 트리 | caption-region | ★ wiki 권장 |
| fig09 | 37 | 모델과 서비스, 실행 환경을 공통 제어 구조에 연결하는 설정 파일 | caption-region | ★ wiki 권장 |
| tab01 | 4 | Fast와 Max의 구성 및 평가 과제 수 | table-region | 원문 보관 |
| tab02 | 4 | 기존 로봇과 컴퓨터 에이전트의 코드 작성, 학습한 스킬 호출, 즉시 대응 기능 비교 | manual | 원문 보관 |
| tab03 | 6 | 로봇과 컴퓨터에서 달라지는 입력과 명령, 적용 범위와 거부 조건 | manual | ★ wiki 권장 |
| tab04 | 11 | 벤치마크별 점수와 성공률, 과제 한 번당 모델 호출 수와 비용 | manual | ★ wiki 권장 |
| tab05 | 12 | Open을 제외한 네 영역에서 Fast와 Max 및 사람이 기록한 점수와 성공률 | manual | ★ wiki 권장 |
| tab06 | 14 | Minecraft에서 도구를 제작한 시점부터 엔더 드래곤을 처치하기까지의 기록 | table-region | 원문 보관 |
| tab07 | 15 | 다섯 위험 상황에서 트리 구성에 따른 생존 횟수와 첫 대응 시간 | manual | ★ wiki 권장 |
| tab08 | 16 | 프로그램 작성과 학습한 스킬 호출을 허용한 범위에 따른 성능 | manual | ★ wiki 권장 |
| tab09 | 17 | Fast의 언어 모델 또는 학습한 policy 하나를 교체한 결과 | manual | ★ wiki 권장 |
| tab10 | 18 | 이전 실행에서 얻은 메모를 추가했을 때 초기 설정별 점수 변화 | manual | ★ wiki 권장 |
| tab11 | 24 | 같은 양팔 로봇을 제어하는 Fast와 Max의 모델 구성과 호출 제한 | manual | ★ wiki 권장 |
| tab12 | 25 | Fast 구성 요소별 실험에서 바꾼 설정 파일과 항목 | manual | 원문 보관 |
| tab13 | 26 | 그리퍼 하강 실험에서 정지 조건 유무에 따른 소요 시간과 관절 오차 | manual | ★ wiki 권장 |
| tab14 | 29 | RoboDojo 전체 평가의 모델별 점수와 성공률 및 비용 | manual | 원문 보관 |
| tab15 | 29 | Simate-beta 단독 실행과 Fast의 다섯 영역별 점수 차이 | manual | ★ wiki 권장 |
| tab16 | 30 | Fast와 비교 모델의 과제별 점수 및 Open 첫 과제 | manual | 원문 보관 |
| tabc16 | 31 | Open 나머지 일곱 과제에서 Fast와 비교 모델의 점수 | manual | 원문 보관 |
| tab17 | 31 | Simate-beta와 Fast의 과제별 점수 비교 전반부 | manual | 원문 보관 |
| tabc17 | 32 | Memory 후반과 Open에서 Simate-beta와 Fast의 과제별 점수 | manual | 원문 보관 |
| tab18 | 32 | 일반화 과제 12개에서 표준 배치와 무작위 배치에 따른 Max 성능 차이 | manual | ★ wiki 권장 |
| tab19 | 32 | Max의 과제별 성공률과 점수 중 처음 여덟 과제 | manual | 원문 보관 |
| tabc19 | 33 | Max의 나머지 26개 과제 결과와 과제 평균 및 영역 평균 | manual | 원문 보관 |
| tab20 | 34 | 명령 거부 방식별 로봇 점수와 안전 검사 결과 및 데스크톱 차단 횟수 | table-region | ★ wiki 권장 |
| tab21 | 34 | 모델과 환경을 추가할 때 필요한 파일 수와 코드 줄 수 | manual | 원문 보관 |
| tab22 | 34 | OSWorld의 응용 프로그램별 결과와 개발용 및 평가용 과제 점수 | table-region | ★ wiki 권장 |
