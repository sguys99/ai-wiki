---
title: "Harness^2: Building Robotic Harnesses with a VLM Harness for Fine-Grained Manipulation"
type: paper
year: 2026
category: physical-ai
raw_path: raw/papers/li-2026-harness2-building-robotic-harnesses-with.pdf
raw_filename: "li-2026-harness2-building-robotic-harnesses-with.pdf"
source_collection: external
authors: "Zekai Li, Jiayi Yu, Jinlu Zhang, Leyao Wei, Xinze Liu, Zekun Qi, Yuxuan Wan, Luyang Niu, Sikai Liang, Ruixi Yu, Xuchuan Chen, Zhuo Cao, Dairu Liu, Yintianrun Zhang, YingSheng Zhang, He Wang, Yizhou Wang, Li Yi"
arxiv_id: "2611.41846"
url: "https://arxiv.org/abs/2611.41846v2"
tags: [physical-ai, manipulation, robot-learning, sim2real]
figures:
  - id: fig01
    label: Figure 1
    kind: figure
    file: assets/li-2026-harness2-building-robotic-harnesses-with/fig01.png
    raw: raw/papers/li-2026-harness2-building-robotic-harnesses-with-figures/fig01.png
    caption: "충전기와 달걀 과제로 본 시뮬레이션 학습, 도구 구성, 실제 로봇 실행 결과"
    page: 2
    bbox_norm: [0.1444,0.0729,0.8556,0.4408]
    strategy: caption-region
    curated: true
  - id: fig02
    label: Figure 2
    kind: figure
    file: assets/li-2026-harness2-building-robotic-harnesses-with/fig02.png
    raw: raw/papers/li-2026-harness2-building-robotic-harnesses-with-figures/fig02.png
    caption: "외부 harness가 실패 단계를 고치는 과정과 내부 harness가 충전기를 연결하는 순서"
    page: 4
    bbox_norm: [0.1193,0.0871,0.8807,0.4533]
    strategy: manual
    curated: true
  - id: fig03
    label: Figure 3
    kind: figure
    file: assets/li-2026-harness2-building-robotic-harnesses-with/fig03.png
    raw: raw/papers/li-2026-harness2-building-robotic-harnesses-with-figures/fig03.png
    caption: "머리와 손목 카메라 영상에서 비교한 KPNet과 SAM3의 콘센트 위치 추정 오차"
    page: 10
    bbox_norm: [0.1111,0.0783,0.8905,0.3801]
    strategy: manual
    curated: true
  - id: fig04
    label: Figure 4
    kind: figure
    file: assets/li-2026-harness2-building-robotic-harnesses-with/fig04.png
    raw: raw/papers/li-2026-harness2-building-robotic-harnesses-with-figures/fig04.png
    caption: "달걀 옮기기, 충전기 연결, 열쇠 삽입의 실제 로봇 단계별 사진"
    page: 20
    bbox_norm: [0.106,0.073,0.894,0.3805]
    strategy: caption-region
    curated: true
  - id: fig05
    label: Figure 5
    kind: figure
    file: assets/li-2026-harness2-building-robotic-harnesses-with/fig05.png
    raw: raw/papers/li-2026-harness2-building-robotic-harnesses-with-figures/fig05.png
    caption: "외부 harness를 구성하는 코딩 에이전트와 78줄 방법 노트 등 텍스트 입력"
    page: 20
    bbox_norm: [0.1079,0.4554,0.4929,0.5365]
    strategy: caption-region
    curated: true
  - id: tab01
    label: Table 1
    kind: table
    file: assets/li-2026-harness2-building-robotic-harnesses-with/tab01.png
    raw: raw/papers/li-2026-harness2-building-robotic-harnesses-with-figures/tab01.png
    caption: "여덟 과제의 단계별 VLA 스킬, 위치 추정기, 스크립트 배정"
    page: 5
    bbox_norm: [0.5098,0.0758,0.8889,0.2917]
    strategy: manual
    curated: false
  - id: tab02
    label: Table 2
    kind: table
    file: assets/li-2026-harness2-building-robotic-harnesses-with/tab02.png
    raw: raw/papers/li-2026-harness2-building-robotic-harnesses-with-figures/tab02.png
    caption: "RoboDojo 여덟 과제의 공식 배치에서 측정한 첫 시도 성공률"
    page: 8
    bbox_norm: [0.1536,0.0758,0.8464,0.2008]
    strategy: manual
    curated: true
  - id: tab03
    label: Table 3
    kind: table
    file: assets/li-2026-harness2-building-robotic-harnesses-with/tab03.png
    raw: raw/papers/li-2026-harness2-building-robotic-harnesses-with-figures/tab03.png
    caption: "실제 양팔 로봇 세 과제의 성공 횟수와 실행 시간"
    page: 8
    bbox_norm: [0.518,0.3333,0.8807,0.4545]
    strategy: manual
    curated: true
  - id: tab04
    label: Table 4
    kind: table
    file: assets/li-2026-harness2-building-robotic-harnesses-with/tab04.png
    raw: raw/papers/li-2026-harness2-building-robotic-harnesses-with-figures/tab04.png
    caption: "충전기 조작 단계에서 교사를 학생으로 교체했을 때의 전체 성공 횟수"
    page: 9
    bbox_norm: [0.1895,0.0758,0.4118,0.1427]
    strategy: manual
    curated: false
  - id: tab05
    label: Table 5
    kind: table
    file: assets/li-2026-harness2-building-robotic-harnesses-with/tab05.png
    raw: raw/papers/li-2026-harness2-building-robotic-harnesses-with-figures/tab05.png
    caption: "충전기, 열쇠, 시험관 과제에서 도구나 스킬 카드 정보를 제거한 결과"
    page: 9
    bbox_norm: [0.5098,0.0758,0.8889,0.2008]
    strategy: manual
    curated: false
  - id: tab06
    label: Table 6
    kind: table
    file: assets/li-2026-harness2-building-robotic-harnesses-with/tab06.png
    raw: raw/papers/li-2026-harness2-building-robotic-harnesses-with-figures/tab06.png
    caption: "충전기를 건넨 뒤 얻은 영상 1,174장의 콘센트 위치 오차와 검출률"
    page: 9
    bbox_norm: [0.5098,0.3523,0.8889,0.4672]
    strategy: manual
    curated: false
  - id: tab07
    label: Table 7
    kind: table
    file: assets/li-2026-harness2-building-robotic-harnesses-with/tab07.png
    raw: raw/papers/li-2026-harness2-building-robotic-harnesses-with-figures/tab07.png
    caption: "다시 수집한 영상 1,212장에서 마스크 종류와 카메라별로 비교한 위치 오차"
    page: 10
    bbox_norm: [0.1111,0.5013,0.4902,0.6692]
    strategy: manual
    curated: false
  - id: tab08
    label: Table 8
    kind: table
    file: assets/li-2026-harness2-building-robotic-harnesses-with/tab08.png
    raw: raw/papers/li-2026-harness2-building-robotic-harnesses-with-figures/tab08.png
    caption: "이전 경험 없이 네 과제의 도구를 구축한 시간과 사람의 개입 횟수"
    page: 11
    bbox_norm: [0.1879,0.0758,0.4118,0.1566]
    strategy: manual
    curated: false
  - id: tab09
    label: Table 9
    kind: table
    file: assets/li-2026-harness2-building-robotic-harnesses-with/tab09.png
    raw: raw/papers/li-2026-harness2-building-robotic-harnesses-with-figures/tab09.png
    caption: "충전기 연결 시뮬레이션에서 두 제어 방식의 VLM 호출 수와 소요 시간"
    page: 11
    bbox_norm: [0.1209,0.3081,0.4804,0.375]
    strategy: manual
    curated: false
  - id: tab10
    label: Table 10
    kind: table
    file: assets/li-2026-harness2-building-robotic-harnesses-with/tab10.png
    raw: raw/papers/li-2026-harness2-building-robotic-harnesses-with-figures/tab10.png
    caption: "여덟 과제 각각에서 리더보드 최고 기록 대비 얻은 성공률 배수"
    page: 16
    bbox_norm: [0.5899,0.0758,0.8088,0.2563]
    strategy: manual
    curated: false
  - id: tab11
    label: Table 11
    kind: table
    file: assets/li-2026-harness2-building-robotic-harnesses-with/tab11.png
    raw: raw/papers/li-2026-harness2-building-robotic-harnesses-with-figures/tab11.png
    caption: "공식 난수 시드 세 개와 기본 및 무작위 배치별 첫 시도 성공 횟수"
    page: 16
    bbox_norm: [0.5098,0.3396,0.8889,0.5076]
    strategy: manual
    curated: false
  - id: tab12
    label: Table 12
    kind: table
    file: assets/li-2026-harness2-building-robotic-harnesses-with/tab12.png
    raw: raw/papers/li-2026-harness2-building-robotic-harnesses-with-figures/tab12.png
    caption: "표준 TD3와 단계별 교사 학습의 action 단위 및 기준 제어기 차이"
    page: 17
    bbox_norm: [0.5098,0.0758,0.8889,0.1654]
    strategy: manual
    curated: false
  - id: tab13
    label: Table 13
    kind: table
    file: assets/li-2026-harness2-building-robotic-harnesses-with/tab13.png
    raw: raw/papers/li-2026-harness2-building-robotic-harnesses-with-figures/tab13.png
    caption: "DAgger와 학생 학습에서 비교한 교사 혼합 단위, 학습 레이블, 재학습 시작점"
    page: 18
    bbox_norm: [0.1111,0.0758,0.4902,0.1591]
    strategy: manual
    curated: false
  - id: tab14
    label: Table 14
    kind: table
    file: assets/li-2026-harness2-building-robotic-harnesses-with/tab14.png
    raw: raw/papers/li-2026-harness2-building-robotic-harnesses-with-figures/tab14.png
    caption: "학생 학습의 데이터 수집 설정과 동결한 부분, 학습한 부분의 규모"
    page: 18
    bbox_norm: [0.5098,0.0758,0.8889,0.2462]
    strategy: manual
    curated: false
  - id: tab15
    label: Table 15
    kind: table
    file: assets/li-2026-harness2-building-robotic-harnesses-with/tab15.png
    raw: raw/papers/li-2026-harness2-building-robotic-harnesses-with-figures/tab15.png
    caption: "도구 배정, 경험 라이브러리, 반복 수정에 더 단순한 대안을 적용한 결과"
    page: 21
    bbox_norm: [0.1111,0.0758,0.4902,0.2828]
    strategy: manual
    curated: false
  - id: tab16
    label: Table 16
    kind: table
    file: assets/li-2026-harness2-building-robotic-harnesses-with/tab16.png
    raw: raw/papers/li-2026-harness2-building-robotic-harnesses-with-figures/tab16.png
    caption: "열쇠 과제에서 평가한 아홉 버전의 수정 내용과 시드 1 성공률"
    page: 21
    bbox_norm: [0.134,0.3371,0.4657,0.5833]
    strategy: manual
    curated: false
  - id: tab17
    label: Table 17
    kind: table
    file: assets/li-2026-harness2-building-robotic-harnesses-with/tab17.png
    raw: raw/papers/li-2026-harness2-building-robotic-harnesses-with-figures/tab17.png
    caption: "충전기 근접 영상에서 KPNet과 DINOv3 기반 추정기의 위치 오차 비교"
    page: 22
    bbox_norm: [0.1111,0.0758,0.4902,0.1553]
    strategy: manual
    curated: false
---

## 한 줄 요약 (One-line Summary)

Harness²는 로봇이 실패하는 단계를 시뮬레이션에서 찾아 제어 스킬이나 위치 추정기를 학습시키고, 실제 실행에서는 VLM이 완성된 도구를 골라 쓰게 한다.

## 1. 자료 정보 (Document Information)

- Zekai Li 외 17명의 로봇 학습 논문으로 arXiv v2 전체 22쪽을 기준으로 한다.
- RoboDojo의 양팔 로봇 환경에서 도구를 구축하고 ARX X5 두 대로 구성한 실제 장치에서 세 과제를 평가했다.
- 본문 3절은 방법, 4절은 평가를 다룬다. 부록 A~G에 배치별 결과, 학습 설정, 외부 harness의 수정 이력과 실행 시간 산정 방식이 있다.

## 2. 주요 기여 (Key Contributions)

1. 외부 harness의 코딩 에이전트는 과제 공통 방법 노트를 읽고 시뮬레이터에서 필요한 도구를 만든다. 내부 harness는 배포할 VLM, 도구 선택 안내와 과제별 도구의 조합이다.
2. 전체 상태를 읽는 교사가 성공한 단계에서 영상 기반 학생이 같은 일을 해낼 수 있는지 측정한다. 어느 단계에서 빠른 제어가 필요하고 어디에서 더 정밀한 위치 측정이 필요한지 이 결과로 결정한다.
3. RoboDojo 여덟 과제의 첫 시도 성공률 평균은 69.0%다. 실제 로봇 시연 데이터(demonstration) 없이 두 삽입 과제에서 각각 10회 중 9회 성공했다.

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

외부 harness는 Claude Opus 5.5로 동작한다. 실패가 모이는 지점에서 과제를 나눈 뒤 각 단계에 성공 판정과 실행 한도를 둔다. 단계별 성공률을 측정해 기준에 처음 미달한 단계를 수정한다. 같은 배치에서 비교해 성공률이 오른 후보만 채택하고 수정 이력을 경험 라이브러리에 남긴다.

교사 policy는 시뮬레이터의 전체 상태로 다음 action을 정한다. 앞 단계의 교사가 실제로 도달한 상태에서 TD3로 학습한다. 학생 π0.5는 카메라 세 대의 RGB 영상과 로봇 자체 센서값으로 교사의 동작을 배운다. DAgger로 학생이 방문한 상태에도 교사의 정답을 붙인다. 학생이 예측하는 50개 제어 명령 가운데 처음 5개를 실행한 뒤 센서값을 갱신한다.

KPNet은 물체 CAD의 기준점이 영상 어디에 있고 보이는지를 예측한다. 보이는 점과 카메라 보정값으로 PnP가 물체의 위치와 방향을 복원한다. 내부 harness의 Astra는 이 측정값으로 다음 단계를 선택한다. 자주 반복하는 정렬은 스크립트가 제어 주기마다 오차를 읽고 수정할 수 있다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

| 공식 배치 첫 시도 | 기존 과제별 최고 기록 평균 | Harness² 평균 |
|---|---:|---:|
| 기존 최고 기록이 낮은 다섯 과제 | 22.8% | 52.8% |
| 삽입 세 과제 | 64.7% | 96.0% |
| 여덟 과제 전체 | 38.5% | 69.0% |

- 충전기 연결에서 앞 세 단계만 학생에게 맡기면 전체 28회 중 20회, 정렬과 삽입만 학생에게 맡기면 28회 중 0회 성공했다(표 4).
- 위치 추정기를 제거하면 충전기, 열쇠, 시험관의 성공률은 각각 20.0%, 3.6%, 0.0%였다. 스크립트 제거 시 열쇠는 0.0%, 시험관은 85.5%였다(표 5).
- 충전기 위치 추정 호출 1,174회에서 KPNet의 검출 성공 프레임 기준 오차 중앙값은 0.5 mm였다. 미검출까지 포함한 전체 프레임의 67.2%, 근접 프레임의 78.7%에서 오차가 3 mm 미만이었다(표 6).
- 실제 로봇의 충전기, 열쇠, 달걀 성공 횟수는 각 10회 중 9회, 9회, 5회였다. 과제당 실제 시연 데이터 100개로 학습한 π0.5는 각각 2회, 0회, 5회였다(표 3).
- 충전기 시뮬레이션에서 직접 제어와 Harness²의 호출 수 중앙값은 각각 80회와 31회였다. 실패를 실행 한도까지의 시간으로 집계하면 시간 중앙값은 각각 1,956초와 1,049초였다(표 9).

## 5. 한계와 향후 과제 (Limitations and Future Work)

물체별 위치 추정기를 학습하려면 과제 시뮬레이터와 CAD가 필요하다. 실제 실험에는 시뮬레이션 물체를 3D 프린터로 출력해 사용했다. 다른 로봇 형상에서의 전이와 로봇 동작 중 VLM이 다음 판단을 내리는 비동기 실행은 후속 과제다.

달걀 과제에서는 실제 시연 데이터로 학습한 모델과 동률이었다. 실제 로봇에서 직접 VLM 제어에 걸리는 시간은 시뮬레이션 제어 스텝 수로 추정했다. 이전 경험 없이 만든 충전기 도구의 첫 보고 버전에는 사람의 절차 교정이 한 차례 있었다.

## 6. 관련 연구 (Related Work)

- [[physical-ai/black-2025-pi05-a-vision-language-action-model-with|π0.5]]는 단계별 스킬을 실행하는 학생 모델이자 과제별 시연 데이터로 학습하는 비교 모델이다.
- [[physical-ai/cai-2026-has-gpt-6-astra-achieved-embodied-intelligence|GPT-6 Astra의 로봇 제어 평가]]는 Harness²가 기본 VLM으로 사용하는 Astra의 직접 제어 성능을 이해하는 배경이다.

## 7. 용어집 (Glossary)

| 용어 | 이 논문에서의 의미 |
|---|---|
| outer harness | 시뮬레이션에서 단계를 나누고 필요한 도구를 만들고 시험하는 코딩 에이전트 환경 |
| inner harness | 배포 시 VLM이 단계별 도구를 선택해 실행하는 구성 |
| takeover probe | 교사가 성공하는 실행의 특정 구간을 학생에게 맡겨 전체 성공이 유지되는지 확인하는 시험 |
| KPNet | 영상에서 물체 기준점의 위치와 가시성을 추정하는 신경망 |
| experience library | 이전 시도에서 얻은 단계별 학습법, 실패와 수정 기록, 학습 가중치를 쌓는 저장소 |

## 8. 그림 후보 (Figure Candidates)

| id | page | caption | strategy | 추천 |
|---|---|---|---|---|
| fig01 | 2 | 충전기와 달걀 과제로 본 시뮬레이션 학습, 도구 구성, 실제 로봇 실행 결과 | caption-region | ★ wiki 권장 |
| fig02 | 4 | 외부 harness가 실패 단계를 고치는 과정과 내부 harness가 충전기를 연결하는 순서 | manual | ★ wiki 권장 |
| fig03 | 10 | 머리와 손목 카메라 영상에서 비교한 KPNet과 SAM3의 콘센트 위치 추정 오차 | manual | ★ wiki 권장 |
| fig04 | 20 | 달걀 옮기기, 충전기 연결, 열쇠 삽입의 실제 로봇 단계별 사진 | caption-region | ★ wiki 권장 |
| fig05 | 20 | 외부 harness를 구성하는 코딩 에이전트와 78줄 방법 노트 등 텍스트 입력 | caption-region | ★ wiki 권장 |
| tab01 | 5 | 여덟 과제의 단계별 VLA 스킬, 위치 추정기, 스크립트 배정 | manual | 세부 근거 |
| tab02 | 8 | RoboDojo 여덟 과제의 공식 배치에서 측정한 첫 시도 성공률 | manual | ★ wiki 권장 |
| tab03 | 8 | 실제 양팔 로봇 세 과제의 성공 횟수와 실행 시간 | manual | ★ wiki 권장 |
| tab04 | 9 | 충전기 조작 단계에서 교사를 학생으로 교체했을 때의 전체 성공 횟수 | manual | 세부 근거 |
| tab05 | 9 | 충전기, 열쇠, 시험관 과제에서 도구나 스킬 카드 정보를 제거한 결과 | manual | 세부 근거 |
| tab06 | 9 | 충전기를 건넨 뒤 얻은 영상 1,174장의 콘센트 위치 오차와 검출률 | manual | 세부 근거 |
| tab07 | 10 | 다시 수집한 영상 1,212장에서 마스크 종류와 카메라별로 비교한 위치 오차 | manual | 세부 근거 |
| tab08 | 11 | 이전 경험 없이 네 과제의 도구를 구축한 시간과 사람의 개입 횟수 | manual | 세부 근거 |
| tab09 | 11 | 충전기 연결 시뮬레이션에서 두 제어 방식의 VLM 호출 수와 소요 시간 | manual | 세부 근거 |
| tab10 | 16 | 여덟 과제 각각에서 리더보드 최고 기록 대비 얻은 성공률 배수 | manual | 세부 근거 |
| tab11 | 16 | 공식 난수 시드 세 개와 기본 및 무작위 배치별 첫 시도 성공 횟수 | manual | 세부 근거 |
| tab12 | 17 | 표준 TD3와 단계별 교사 학습의 action 단위 및 기준 제어기 차이 | manual | 세부 근거 |
| tab13 | 18 | DAgger와 학생 학습에서 비교한 교사 혼합 단위, 학습 레이블, 재학습 시작점 | manual | 세부 근거 |
| tab14 | 18 | 학생 학습의 데이터 수집 설정과 동결한 부분, 학습한 부분의 규모 | manual | 세부 근거 |
| tab15 | 21 | 도구 배정, 경험 라이브러리, 반복 수정에 더 단순한 대안을 적용한 결과 | manual | 세부 근거 |
| tab16 | 21 | 열쇠 과제에서 평가한 아홉 버전의 수정 내용과 시드 1 성공률 | manual | 세부 근거 |
| tab17 | 22 | 충전기 근접 영상에서 KPNet과 DINOv3 기반 추정기의 위치 오차 비교 | manual | 세부 근거 |
