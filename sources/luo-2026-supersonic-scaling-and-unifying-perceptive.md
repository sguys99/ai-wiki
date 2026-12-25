---
title: "SuperSONIC: Scaling and Unifying Perceptive Skills for Humanoid Loco-manipulation"
type: paper
year: 2026
category: physical-ai
raw_path: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive.pdf
raw_filename: "luo-2026-supersonic-scaling-and-unifying-perceptive.pdf"
source_collection: external
authors: "Zhengyi Luo, Jinhyung Park, Fernando Castañeda, Chenran Li, Qingwei Ben, Ye Yuan, Tingwu Wang, Zhenhao Zhou, Xueting Li, David Sami, Jingbo Wang, Yu Lei, Zi-Ang Cao, Zi Wang, Dvij Kalaria, Mengchao Zhang, David Minor, Xianghui Xie, Aryan Mangla, Hanwen Wang, Tianyi Xie, Yan Chang, Yuchen Deng, Fengyuan Hu, Umar Iqbal, Eugene Jeong, Jan Kautz, Yitang Li, Edy Lim, Chirag Majithia, Soha Pouya, Yun Qian, Guanzhi Wang, Jing Wang, Haoyang Weng, Sam Wu, Mengda Xu, Shenli Yuan, Simon Yuen, Ruijie Zheng, Linxi “Jim” Fan, Yuke Zhu"
url: "https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf"
project_url: "https://nvlabs.github.io/SuperSONIC/"
tags: [physical-ai, humanoid, rl-control, manipulation]
figures:
  - id: fig01
    label: Figure 1
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig01.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig01.png
    caption: "G1의 단차 통과, 문 열기, 물체 운반 사례"
    page: 4
    bbox_norm: [0, 0.077, 0.985, 0.5402]
    strategy: caption-region
    curated: false
  - id: fig02
    label: Figure 2
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig02.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig02.png
    caption: "같은 화면에서 지시문과 표식으로 서로 다른 과제를 지정하는 방법"
    page: 5
    bbox_norm: [0.0947, 0.0591, 0.9084, 0.5273]
    strategy: caption-region
    curated: false
  - id: fig03
    label: Figure 3
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig03.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig03.png
    caption: "두 학습 단계의 데이터 시간과 표본 추출 비중"
    page: 6
    bbox_norm: [0.0344, 0.5822, 0.9316, 0.8418]
    strategy: caption-region
    curated: true
  - id: fig04
    label: Figure 4
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig04.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig04.png
    caption: "높이가 다른 물체를 집어 여러 받침면에 놓는 과정과 물체 종류"
    page: 7
    bbox_norm: [0.0954, 0.4119, 0.9046, 0.8181]
    strategy: caption-region
    curated: false
  - id: fig05
    label: Figure 5
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig05.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig05.png
    caption: "서랍과 여닫이문을 조작하는 동작과 설비 모형"
    page: 8
    bbox_norm: [0.0954, 0.4047, 0.9046, 0.8369]
    strategy: caption-region
    curated: false
  - id: fig06
    label: Figure 6
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig06.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig06.png
    caption: "연석부터 경사로까지 지형별 동작과 바닥 형상"
    page: 9
    bbox_norm: [0.0811, 0.2543, 0.9189, 0.5775]
    strategy: caption-region
    curated: false
  - id: fig07
    label: Figure 7
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig07.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig07.png
    caption: "조작자 동작, 로봇 상태와 카메라 영상을 함께 기록하는 경로"
    page: 10
    bbox_norm: [0.0843, 0.192, 0.9035, 0.4541]
    strategy: caption-region
    curated: true
  - id: fig08
    label: Figure 8
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig08.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig08.png
    caption: "냉장 진열대에서 촬영한 하나의 기록을 네 스킬로 분할한 시간표"
    page: 10
    bbox_norm: [0.0826, 0.616, 0.9265, 0.8764]
    strategy: caption-region
    curated: true
  - id: fig09
    label: Figure 9
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig09.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig09.png
    caption: "핵심 프레임에 지정한 물체와 손잡이 표식의 이동"
    page: 11
    bbox_norm: [0.0939, 0.0963, 0.9589, 0.4859]
    strategy: caption-region
    curated: false
  - id: fig10
    label: Figure 10
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig10.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig10.png
    caption: "경로와 물체를 맞춘 뒤 물리 실행을 검증하고 영상을 만드는 과정"
    page: 12
    bbox_norm: [0.0815, 0.0761, 0.9059, 0.3895]
    strategy: caption-region
    curated: true
  - id: fig11
    label: Figure 11
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig11.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig11.png
    caption: "라디오와 손가락의 간격 조절부터 들어 올린 뒤의 하중 시험까지"
    page: 12
    bbox_norm: [0.0589, 0.508, 0.9067, 0.6314]
    strategy: caption-region
    curated: true
  - id: fig12
    label: Figure 12
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig12.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig12.png
    caption: "다섯 물체를 집을 때의 손목 굽힘과 회전 각도"
    page: 13
    bbox_norm: [0.0947, 0.3197, 0.9053, 0.4456]
    strategy: caption-region
    curated: false
  - id: fig13
    label: Figure 13
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig13.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig13.png
    caption: "같은 라디오를 집는 동작의 배경 변화와 다양한 받침면"
    page: 14
    bbox_norm: [0.0947, 0.1083, 0.9053, 0.486]
    strategy: caption-region
    curated: false
  - id: fig14
    label: Figure 14
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig14.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig14.png
    caption: "계단 모서리와 발의 간격을 맞추고 첫발을 바꿔 만든 오르기 동작"
    page: 15
    bbox_norm: [0.0908, 0.0939, 0.9053, 0.5141]
    strategy: caption-region
    curated: true
  - id: fig15
    label: Figure 15
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig15.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig15.png
    caption: "직선과 곡선 계단, 높은 단과 연석에서의 발 위치"
    page: 16
    bbox_norm: [0.0947, 0.0939, 0.9053, 0.3444]
    strategy: caption-region
    curated: false
  - id: fig16
    label: Figure 16
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig16.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig16.png
    caption: "스캔과 재구성, 직접 제작과 언어 모델 생성으로 확보한 장면"
    page: 17
    bbox_norm: [0.0947, 0.0939, 0.9053, 0.4297]
    strategy: caption-region
    curated: false
  - id: fig17
    label: Figure 17
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig17.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig17.png
    caption: "보행자와 장애물의 위치에 따른 실내외 이동 경로"
    page: 18
    bbox_norm: [0.0947, 0.0939, 0.9054, 0.7288]
    strategy: caption-region
    curated: false
  - id: fig18
    label: Figure 18
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig18.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig18.png
    caption: "물체를 들고 걷는 방향별 클립 수의 증강 전후 비교"
    page: 19
    bbox_norm: [0.0947, 0.2287, 0.9053, 0.4703]
    strategy: caption-region
    curated: false
  - id: fig19
    label: Figure 19
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig19.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig19.png
    caption: "걷기에 물체를 든 팔 자세를 결합하고 좌우를 바꾸는 방법"
    page: 20
    bbox_norm: [0.0947, 0.0939, 0.9053, 0.3721]
    strategy: caption-region
    curated: false
  - id: fig20
    label: Figure 20
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig20.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig20.png
    caption: "전신 동작과 접촉 목표를 별도로 압축해 관절 목표를 만드는 제어기"
    page: 21
    bbox_norm: [0.0956, 0.0942, 0.9045, 0.3324]
    strategy: caption-region
    curated: true
  - id: fig21
    label: Figure 21
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig21.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig21.png
    caption: "네 과제군에서 한 제어기가 참조 동작을 따라가는 모습"
    page: 24
    bbox_norm: [0.0947, 0.2392, 0.9054, 0.6902]
    strategy: caption-region
    curated: false
  - id: fig22
    label: Figure 22
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig22.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig22.png
    caption: "미래 영상과 전신 명령을 함께 예측하는 flow matching 구조"
    page: 26
    bbox_norm: [0.097, 0.0964, 0.903, 0.3723]
    strategy: caption-region
    curated: true
  - id: fig23
    label: Figure 23
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig23.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig23.png
    caption: "Qwen이 텍스트 한 토큰 또는 전신 명령 한 묶음을 생성하는 경로"
    page: 27
    bbox_norm: [0, 0.6025, 0.9024, 0.7609]
    strategy: caption-region
    curated: true
  - id: fig24
    label: Figure 24
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig24.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig24.png
    caption: "언어로 지정한 달리기, 회전과 쪼그리기"
    page: 29
    bbox_norm: [0.0947, 0.0939, 0.9053, 0.3396]
    strategy: caption-region
    curated: false
  - id: fig25
    label: Figure 25
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig25.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig25.png
    caption: "같은 조향 명령에 서로 다른 팔과 무릎 자세를 결합한 결과"
    page: 29
    bbox_norm: [0.0947, 0.3845, 0.9053, 0.6306]
    strategy: caption-region
    curated: false
  - id: fig26
    label: Figure 26
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig26.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig26.png
    caption: "방향과 자세를 따로 지정한 보행 및 누운 상태에서 일어나기"
    page: 30
    bbox_norm: [0.0947, 0.0939, 0.9053, 0.3377]
    strategy: caption-region
    curated: true
  - id: fig27
    label: Figure 27
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig27.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig27.png
    caption: "머리 카메라에서 물체와 목적지를 추적하는 십자선"
    page: 31
    bbox_norm: [0.0947, 0.0939, 0.9053, 0.4225]
    strategy: caption-region
    curated: true
  - id: fig28
    label: Figure 28
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig28.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig28.png
    caption: "기존 제어기의 토크 반응에 맞춰 새 토큰을 찾기 전후의 골반 경로"
    page: 32
    bbox_norm: [0.0947, 0.4407, 0.9053, 0.6746]
    strategy: caption-region
    curated: true
  - id: fig29
    label: Figure 29
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig29.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig29.png
    caption: "시뮬레이터에서 실행 결과를 다시 학습에 반영하는 과정"
    page: 33
    bbox_norm: [0, 0.6102, 1, 0.7605]
    strategy: caption-region
    curated: false
  - id: fig30
    label: Figure 30
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig30.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig30.png
    caption: "같은 시작 상태에서 여러 발 디딤과 접근 경로를 시도한 예"
    page: 34
    bbox_norm: [0.0947, 0.2591, 0.9054, 0.5655]
    strategy: caption-region
    curated: true
  - id: fig31
    label: Figure 31
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig31.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig31.png
    caption: "학습 중 계단, 이동, 집기와 놓기의 성공 판정"
    page: 35
    bbox_norm: [0.0947, 0.0938, 0.9054, 0.2415]
    strategy: caption-region
    curated: false
  - id: fig32
    label: Figure 32
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig32.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig32.png
    caption: "공간 메모리와 실행 기록을 이용해 소파 옆 경유지를 선택하는 과정"
    page: 37
    bbox_norm: [0.0496, 0.0914, 0.9188, 0.3391]
    strategy: caption-region
    curated: true
  - id: fig33
    label: Figure 33
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig33.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig33.png
    caption: "다섯 과제에서 Flow-GRPO 적용 전후의 성공률과 개선 폭"
    page: 38
    bbox_norm: [0.0947, 0.6424, 0.9053, 0.8044]
    strategy: caption-region
    curated: true
  - id: fig34
    label: Figure 34
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig34.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig34.png
    caption: "학습 전후 발끝 접촉, 통로 여유 공간과 상자를 놓은 지점 비교"
    page: 40
    bbox_norm: [0.0947, 0.0939, 0.9054, 0.4742]
    strategy: caption-region
    curated: true
  - id: fig35
    label: Figure 35
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig35.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig35.png
    caption: "같은 모델로 실제 환경에서 물체를 다루고 장애물과 계단을 통과한 사례"
    page: 41
    bbox_norm: [0.0947, 0.4177, 0.9053, 0.709]
    strategy: caption-region
    curated: true
  - id: fig36
    label: Figure 36
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig36.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig36.png
    caption: "병과 장난감 운반, 서랍과 방문 열기의 시간 순서"
    page: 42
    bbox_norm: [0.0947, 0.1902, 0.9053, 0.3118]
    strategy: caption-region
    curated: false
  - id: fig37
    label: Figure 37
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig37.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig37.png
    caption: "실내외 계단과 높은 단을 통과하는 G1"
    page: 43
    bbox_norm: [0.0947, 0.0939, 0.9053, 0.2155]
    strategy: caption-region
    curated: false
  - id: fig38
    label: Figure 38
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig38.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig38.png
    caption: "표지판과 기둥 및 가구 사이를 지나는 실제 보행"
    page: 43
    bbox_norm: [0.0947, 0.6702, 0.9053, 0.7918]
    strategy: caption-region
    curated: false
  - id: fig39
    label: Figure 39
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig39.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig39.png
    caption: "다섯 건의 배달과 여섯 물체 분류를 수행한 두 연속 시연"
    page: 45
    bbox_norm: [0.0975, 0.0944, 0.9025, 0.6071]
    strategy: caption-region
    curated: true
  - id: fig40
    label: Figure 40
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig40.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig40.png
    caption: "스킬별 영상 적합성을 평가하는 27개 검사 항목"
    page: 57
    bbox_norm: [0.2016, 0.2795, 0.7985, 0.7018]
    strategy: caption-region
    curated: false
  - id: fig41
    label: Figure 41
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig41.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig41.png
    caption: "시연 구간의 품질을 검토하는 시각 언어 모델용 프롬프트"
    page: 58
    bbox_norm: [0.0954, 0.6138, 0.9046, 0.8514]
    strategy: caption-region
    curated: false
  - id: fig42
    label: Figure 42
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig42.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig42.png
    caption: "그리퍼를 닫기 직전의 측정 자세와 모의 자세"
    page: 63
    bbox_norm: [0.0822, 0.5038, 0.9023, 0.6869]
    strategy: caption-region
    curated: false
  - id: fig43
    label: Figure 43
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig43.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig43.png
    caption: "학습 물체 821종 가운데 100종의 모습"
    page: 65
    bbox_norm: [0.0947, 0.1862, 0.9053, 0.7594]
    strategy: caption-region
    curated: false
  - id: fig44
    label: Figure 44
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig44.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig44.png
    caption: "바닥 물체를 향한 몸 회전과 측면 뻗기"
    page: 67
    bbox_norm: [0.1007, 0.0956, 0.9027, 0.3841]
    strategy: caption-region
    curated: false
  - id: fig45
    label: Figure 45
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig45.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig45.png
    caption: "손의 경로를 고정한 채 물체를 놓을 위치를 탐색한 예"
    page: 68
    bbox_norm: [0.0947, 0.4028, 0.9053, 0.7537]
    strategy: caption-region
    curated: false
  - id: fig46
    label: Figure 46
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig46.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig46.png
    caption: "머리와 오른쪽 손목에서 동시에 본 집기 동작"
    page: 72
    bbox_norm: [0.0947, 0.2628, 0.9052, 0.595]
    strategy: caption-region
    curated: false
  - id: fig47
    label: Figure 47
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig47.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig47.png
    caption: "배경과 받침면에 따른 모의 집기 영상"
    page: 73
    bbox_norm: [0.0247, 0.2294, 0.9271, 0.8409]
    strategy: caption-region
    curated: false
  - id: fig48
    label: Figure 48
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig48.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig48.png
    caption: "발이 높은 단의 가장자리를 피하도록 경계를 조정하는 과정"
    page: 76
    bbox_norm: [0.0947, 0.1093, 0.9053, 0.2598]
    strategy: caption-region
    curated: false
  - id: fig49
    label: Figure 49
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig49.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig49.png
    caption: "긴 계단에서 옆으로 밀린 뒤 원래 경로로 복귀한 예"
    page: 79
    bbox_norm: [0.0947, 0.0939, 0.9053, 0.3629]
    strategy: caption-region
    curated: false
  - id: fig50
    label: Figure 50
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig50.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig50.png
    caption: "같은 하강 동작을 폭과 난간이 다른 세 계단에서 재생한 모습"
    page: 80
    bbox_norm: [0.0939, 0.0939, 0.9051, 0.4101]
    strategy: manual
    curated: true
  - id: fig51
    label: Figure 51
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig51.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig51.png
    caption: "머리 카메라에 들어오는 계단과 단차의 경계"
    page: 81
    bbox_norm: [0.0947, 0.1105, 0.9053, 0.5124]
    strategy: caption-region
    curated: false
  - id: fig52
    label: Figure 52
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig52.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig52.png
    caption: "계단 통과와 균형 회복을 학습하는 시점별 영상"
    page: 82
    bbox_norm: [0.0947, 0.1884, 0.9072, 0.73]
    strategy: caption-region
    curated: false
  - id: fig53
    label: Figure 53
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig53.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig53.png
    caption: "장면 준비와 장애물 배치부터 보행 생성까지의 과정"
    page: 83
    bbox_norm: [0.0947, 0.082, 1, 0.5418]
    strategy: caption-region
    curated: false
  - id: fig54
    label: Figure 54
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig54.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig54.png
    caption: "이동 학습 장면 11개 계열의 시각적 차이"
    page: 85
    bbox_norm: [0.0947, 0.0939, 0.9053, 0.5307]
    strategy: caption-region
    curated: false
  - id: fig55
    label: Figure 55
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig55.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig55.png
    caption: "충돌용 형상과 이동 가능 영역 및 렌더링한 장면"
    page: 86
    bbox_norm: [0.0947, 0.0939, 0.9053, 0.6427]
    strategy: caption-region
    curated: false
  - id: fig56
    label: Figure 56
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig56.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig56.png
    caption: "통로 장애물, 손에 든 물건과 보행자 모형"
    page: 87
    bbox_norm: [0.0947, 0.0951, 0.9053, 0.5363]
    strategy: caption-region
    curated: false
  - id: fig57
    label: Figure 57
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig57.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig57.png
    caption: "같은 장애물 여덟 종류에 적용한 외관 변화"
    page: 87
    bbox_norm: [0.0947, 0.6159, 0.9053, 0.8647]
    strategy: caption-region
    curated: false
  - id: fig58
    label: Figure 58
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig58.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig58.png
    caption: "보행자를 만나 기다리거나 비켜 가는 상황"
    page: 88
    bbox_norm: [0.0947, 0.1332, 0.9056, 0.7984]
    strategy: caption-region
    curated: false
  - id: fig59
    label: Figure 59
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig59.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig59.png
    caption: "출입구와 경사로 통과 및 몸을 낮추는 짧은 경로"
    page: 89
    bbox_norm: [0.082, 0.0939, 0.9053, 0.3429]
    strategy: caption-region
    curated: false
  - id: fig60
    label: Figure 60
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig60.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig60.png
    caption: "통로 폭과 보행자를 고려해 이동 시연을 다시 계획하는 다섯 단계"
    page: 90
    bbox_norm: [0.0947, 0.0939, 0.9053, 0.626]
    strategy: caption-region
    curated: true
  - id: fig61
    label: Figure 61
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig61.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig61.png
    caption: "능동적으로 목을 움직일 때 머리 카메라에 보이는 범위"
    page: 93
    bbox_norm: [0.0947, 0.0939, 0.9053, 0.6848]
    strategy: caption-region
    curated: false
  - id: fig62
    label: Figure 62
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig62.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig62.png
    caption: "BONES에서 조이스틱 제어용 보행을 고른 기준"
    page: 96
    bbox_norm: [0.0947, 0.0939, 0.9053, 0.3421]
    strategy: caption-region
    curated: false
  - id: fig63
    label: Figure 63
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig63.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig63.png
    caption: "균형 상실과 시간 초과 등 학습 실패 조건을 재현한 장면"
    page: 110
    bbox_norm: [0.0947, 0.1437, 0.9056, 0.7876]
    strategy: caption-region
    curated: false
  - id: fig64
    label: Figure 64
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig64.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig64.png
    caption: "계단에서 발바닥 지지, 미끄러짐과 착지 오류를 판별하는 예"
    page: 111
    bbox_norm: [0.1712, 0.1193, 0.829, 0.812]
    strategy: caption-region
    curated: false
  - id: fig65
    label: Figure 65
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig65.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig65.png
    caption: "목표 선택과 점 추적에서 관절 제어까지의 통신 주기"
    page: 113
    bbox_norm: [0.039, 0.4006, 0.9056, 0.6746]
    strategy: caption-region
    curated: false
  - id: fig66
    label: Figure 66
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig66.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig66.png
    caption: "공유 메모리로 연결된 50 Hz 제어와 500 Hz 기기 통신"
    page: 114
    bbox_norm: [0.1054, 0.3003, 0.8946, 0.6125]
    strategy: caption-region
    curated: true
  - id: fig67
    label: Figure 67
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig67.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig67.png
    caption: "파란 손가락 부품을 장착한 선형 그리퍼"
    page: 115
    bbox_norm: [0.316, 0.4297, 0.684, 0.7719]
    strategy: caption-region
    curated: false
  - id: fig68
    label: Figure 68
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig68.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig68.png
    caption: "머리 외장을 장착하기 전후의 목 구동부"
    page: 116
    bbox_norm: [0.1337, 0.14, 0.8662, 0.4186]
    strategy: caption-region
    curated: false
  - id: fig69
    label: Figure 69
    kind: figure
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/fig69.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/fig69.png
    caption: "실제 이동 평가에 쓴 두 방의 사진과 출발점 및 목표 배치"
    page: 123
    bbox_norm: [0.0831, 0.3944, 0.9053, 0.8097]
    strategy: caption-region
    curated: true
  - id: tab01
    label: Table 1
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab01.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab01.png
    caption: "과제별 손과 몸 목표 입력 확률 및 물체 움직임 평가"
    page: 23
    bbox_norm: [0.0942, 0.0708, 0.9057, 0.3116]
    strategy: table-region
    curated: false
  - id: tab02
    label: Table 2
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab02.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab02.png
    caption: "학습에서 제외한 두 데이터셋의 완주율과 관절 위치 오차"
    page: 37
    bbox_norm: [0.2105, 0.6876, 0.7895, 0.7478]
    strategy: table-region
    curated: false
  - id: tab03
    label: Table 3
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab03.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab03.png
    caption: "일곱 과제에서 전역 목표와 손 목표가 성공률에 미치는 영향"
    page: 38
    bbox_norm: [0.1873, 0.0944, 0.8127, 0.2108]
    strategy: table-region
    curated: false
  - id: tab04
    label: Table 4
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab04.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab04.png
    caption: "문과 경사로를 통과할 때의 충돌 및 주저 횟수"
    page: 39
    bbox_norm: [0.2062, 0.306, 0.7938, 0.4477]
    strategy: table-region
    curated: false
  - id: tab05
    label: Table 5
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab05.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab05.png
    caption: "착지와 방향 및 접촉을 포함한 엄격한 지형 평가"
    page: 39
    bbox_norm: [0.0947, 0.6422, 0.9053, 0.8273]
    strategy: table-region
    curated: false
  - id: tab06
    label: Table 6
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab06.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab06.png
    caption: "조이스틱 속도 오차, 다리 충돌, 일어서기와 자세 유지 비교"
    page: 41
    bbox_norm: [0.0947, 0.0708, 0.9053, 0.2495]
    strategy: table-region
    curated: false
  - id: tab07
    label: Table 7
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab07.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab07.png
    caption: "실제 물체 집기, 놓기와 열기의 시험 횟수와 성공률"
    page: 42
    bbox_norm: [0.0947, 0.536, 0.9053, 0.6406]
    strategy: table-region
    curated: false
  - id: tab08
    label: Table 8
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab08.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab08.png
    caption: "실험실 계단 폭 다섯 조건에서의 완주 결과"
    page: 43
    bbox_norm: [0.2917, 0.2696, 0.7083, 0.3541]
    strategy: table-region
    curated: false
  - id: tab09
    label: Table 9
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab09.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab09.png
    caption: "현장 계단에서 한 번에 전 구간을 통과한 비율"
    page: 43
    bbox_norm: [0.2801, 0.4794, 0.7199, 0.5639]
    strategy: table-region
    curated: false
  - id: tab10
    label: Table 10
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab10.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab10.png
    caption: "실제 두 방에서 조명별 이동 성공률과 충돌 수"
    page: 44
    bbox_norm: [0.2576, 0.1393, 0.7424, 0.2301]
    strategy: table-region
    curated: false
  - id: tab11
    label: Table 11
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab11.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab11.png
    caption: "물체 30개로 비교한 제어기 교체와 토큰 재구성의 효과"
    page: 61
    bbox_norm: [0.3145, 0.2474, 0.6855, 0.3389]
    strategy: table-region
    curated: false
  - id: tab12
    label: Table 12
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab12.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab12.png
    caption: "모의 시연의 과제별 개수와 시간"
    page: 61
    bbox_norm: [0.0947, 0.4731, 0.9053, 0.5706]
    strategy: table-region
    curated: false
  - id: tab13
    label: Table 13
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab13.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab13.png
    caption: "집기 과정의 관절별 제어 계수와 마찰 범위"
    page: 64
    bbox_norm: [0.094, 0.0708, 0.9056, 0.4361]
    strategy: table-region
    curated: false
  - id: tab14
    label: Table 14
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab14.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab14.png
    caption: "손 이동과 몸 회전에 적용한 동작 편집 후보"
    page: 66
    bbox_norm: [0.094, 0.0708, 0.9081, 0.5081]
    strategy: table-region
    curated: false
  - id: tab15
    label: Table 15
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab15.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab15.png
    caption: "모의 집기를 채택하는 단계별 조건"
    page: 69
    bbox_norm: [0.0941, 0.0708, 0.9081, 0.5865]
    strategy: table-region
    curated: false
  - id: tab16
    label: Table 16
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab16.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab16.png
    caption: "렌더러별 광원 및 재질 설정"
    page: 71
    bbox_norm: [0.0937, 0.0708, 0.906, 0.5839]
    strategy: table-region
    curated: false
  - id: tab17
    label: Table 17
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab17.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab17.png
    caption: "받침면과 장면 계열별 집기 학습 자료 분포"
    page: 73
    bbox_norm: [0.0947, 0.0708, 0.9053, 0.2073]
    strategy: table-region
    curated: false
  - id: tab18
    label: Table 18
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab18.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab18.png
    caption: "학습에 채택한 네 가지 동작 수정 방식의 비중"
    page: 74
    bbox_norm: [0.0947, 0.0708, 0.906, 0.2662]
    strategy: table-region
    curated: false
  - id: tab19
    label: Table 19
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab19.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab19.png
    caption: "지형 통과를 학습할 때 바꾼 마찰과 힘의 범위"
    page: 77
    bbox_norm: [0.0942, 0.0708, 0.9056, 0.3892]
    strategy: table-region
    curated: false
  - id: tab20
    label: Table 20
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab20.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab20.png
    caption: "일반 계단 시연을 제외하는 발 접촉 및 자세 조건"
    page: 78
    bbox_norm: [0.0947, 0.0708, 0.9056, 0.3421]
    strategy: table-region
    curated: false
  - id: tab21
    label: Table 21
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab21.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab21.png
    caption: "지형 종류와 오르내리는 방향별 학습 자료 수"
    page: 81
    bbox_norm: [0.0947, 0.6686, 0.9053, 0.7732]
    strategy: table-region
    curated: false
  - id: tab22
    label: Table 22
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab22.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab22.png
    caption: "이동용 장면 계열별 개수와 면적"
    page: 84
    bbox_norm: [0.0947, 0.0708, 0.9053, 0.315]
    strategy: table-region
    curated: false
  - id: tab23
    label: Table 23
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab23.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab23.png
    caption: "이동 경로의 검증 통과와 탈락 사유"
    page: 92
    bbox_norm: [0.3111, 0.0944, 0.6889, 0.2179]
    strategy: table-region
    curated: false
  - id: tab24
    label: Table 24
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab24.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab24.png
    caption: "이동 시나리오와 장면 계열별 구성비"
    page: 94
    bbox_norm: [0.0947, 0.0944, 0.9053, 0.4236]
    strategy: table-region
    curated: false
  - id: tab25
    label: Table 25
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab25.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab25.png
    caption: "조이스틱 제어용 원본과 증강 자료의 규모"
    page: 96
    bbox_norm: [0.1458, 0.5281, 0.8542, 0.6327]
    strategy: table-region
    curated: false
  - id: tab26
    label: Table 26
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab26.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab26.png
    caption: "전신 컨트롤러 학습에 사용한 참조 동작 출처"
    page: 97
    bbox_norm: [0.0933, 0.0708, 0.9076, 0.879]
    strategy: table-region
    curated: false
  - id: tab27
    label: Table 27
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab27.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab27.png
    caption: "제어기 인코더와 디코더의 입출력 차원"
    page: 99
    bbox_norm: [0.0947, 0.0988, 0.9053, 0.8014]
    strategy: table-region
    curated: false
  - id: tab28
    label: Table 28
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab28.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab28.png
    caption: "전신 컨트롤러 강화학습 설정과 보조 손실 가중치"
    page: 100
    bbox_norm: [0.0947, 0.0708, 0.9053, 0.5648]
    strategy: table-region
    curated: false
  - id: tab29
    label: Table 29
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab29.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive/tab29.png
    caption: "과제별 학습 환경 배분과 입력 조건"
    page: 101
    bbox_norm: [0.0939, 0.0939, 0.9061, 0.4171]
    strategy: manual
    curated: false
  - id: tab30
    label: Table 30
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab30.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab30.png
    caption: "제어기 훈련 중 과제를 조기에 종료하는 기준"
    page: 101
    bbox_norm: [0.0947, 0.4509, 0.9053, 0.643]
    strategy: table-region
    curated: false
  - id: tab31
    label: Table 31
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab31.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive/tab31.png
    caption: "공통 motion tracking과 과제별 접촉에 부여하는 점수"
    page: 102
    bbox_norm: [0.0939, 0.0939, 0.9061, 0.7521]
    strategy: manual
    curated: false
  - id: tab32
    label: Table 32
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab32.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab32.png
    caption: "제어기 훈련에서 변화시킨 물성과 센서 오차"
    page: 103
    bbox_norm: [0.0947, 0.0988, 0.9053, 0.6973]
    strategy: table-region
    curated: false
  - id: tab33
    label: Table 33
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab33.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab33.png
    caption: "그리퍼의 초기 상태와 전환 시점에 따른 사건 토큰"
    page: 105
    bbox_norm: [0.0942, 0.5628, 0.9056, 0.9285]
    strategy: table-region
    curated: false
  - id: tab34
    label: Table 34
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab34.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab34.png
    caption: "Qwen 갱신 한 번에 사용하는 과제별 표본 수"
    page: 106
    bbox_norm: [0.0939, 0.5434, 0.9081, 0.9285]
    strategy: table-region
    curated: false
  - id: tab35
    label: Table 35
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab35.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab35.png
    caption: "여러 과제의 시도 수와 과제별 기여도 분배"
    page: 107
    bbox_norm: [0.1979, 0.0944, 0.8021, 0.2116]
    strategy: table-region
    curated: false
  - id: tab36
    label: Table 36
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab36.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab36.png
    caption: "조명, 렌즈와 카메라 위치 변경 범위"
    page: 107
    bbox_norm: [0.1222, 0.451, 0.8778, 0.8029]
    strategy: table-region
    curated: false
  - id: tab37
    label: Table 37
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab37.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab37.png
    caption: "로봇 물성과 초기 자세의 무작위화"
    page: 108
    bbox_norm: [0.0947, 0.0708, 0.9053, 0.4072]
    strategy: table-region
    curated: false
  - id: tab38
    label: Table 38
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab38.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab38.png
    caption: "계단 및 탁자의 형상과 출발 위치 범위"
    page: 108
    bbox_norm: [0.1222, 0.5028, 0.8778, 0.8026]
    strategy: table-region
    curated: false
  - id: tab39
    label: Table 39
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab39.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab39.png
    caption: "과제 종료 시 성공과 실패 유형별 점수"
    page: 109
    bbox_norm: [0.0942, 0.0708, 0.9076, 0.3879]
    strategy: table-region
    curated: false
  - id: tab40
    label: Table 40
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab40.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab40.png
    caption: "모의 시험의 높이와 거리 및 유지 시간 기준"
    page: 112
    bbox_norm: [0.094, 0.0708, 0.906, 0.7106]
    strategy: table-region
    curated: false
  - id: tab41
    label: Table 41
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab41.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab41.png
    caption: "특수 지형과 받침면별 추가 학습 전후 비교"
    page: 113
    bbox_norm: [0.2361, 0.1405, 0.7639, 0.2986]
    strategy: table-region
    curated: false
  - id: tab42
    label: Table 42
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab42.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab42.png
    caption: "motion tracking 평가에 적용한 환경과 종료 설정"
    page: 117
    bbox_norm: [0.0947, 0.0988, 0.9053, 0.5692]
    strategy: table-region
    curated: false
  - id: tab43
    label: Table 43
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab43.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab43.png
    caption: "학습과 겹치는 데이터에서의 지역 좌표 추적 결과"
    page: 118
    bbox_norm: [0.094, 0.0708, 0.9053, 0.269]
    strategy: table-region
    curated: false
  - id: tab44
    label: Table 44
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab44.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab44.png
    caption: "PHUMA 구성 자료별 성공률과 위치 오차"
    page: 119
    bbox_norm: [0.0947, 0.0708, 0.9053, 0.3262]
    strategy: table-region
    curated: false
  - id: tab45
    label: Table 45
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab45.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab45.png
    caption: "LAFAN1 동작 종류별 완주율"
    page: 119
    bbox_norm: [0.0947, 0.3706, 0.9053, 0.5199]
    strategy: table-region
    curated: false
  - id: tab46
    label: Table 46
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab46.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab46.png
    caption: "학습 자료 전체에서 명령 종류별 추적 결과"
    page: 119
    bbox_norm: [0.0947, 0.5688, 0.9053, 0.7117]
    strategy: table-region
    curated: false
  - id: tab47
    label: Table 47
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab47.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab47.png
    caption: "과제별 평가 클립과 물체 이동 성공 조건"
    page: 121
    bbox_norm: [0.0947, 0.0988, 0.9053, 0.4916]
    strategy: table-region
    curated: false
  - id: tab48
    label: Table 48
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab48.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab48.png
    caption: "여러 과제를 평가할 때의 초기 상태와 물성 설정"
    page: 122
    bbox_norm: [0.0947, 0.0708, 0.9053, 0.4481]
    strategy: table-region
    curated: false
  - id: tab49
    label: Table 49
    kind: table
    file: assets/luo-2026-supersonic-scaling-and-unifying-perceptive/tab49.png
    raw: raw/papers/luo-2026-supersonic-scaling-and-unifying-perceptive-figures/tab49.png
    caption: "긴 지형 구간 및 의자 앉기에서 전역 목표의 효과"
    page: 122
    bbox_norm: [0.0947, 0.5049, 0.9053, 0.6363]
    strategy: table-region
    curated: false
---

## 한 줄 요약 (One-line Summary)

SuperSONIC은 사람이 걷고 물체를 다룰 때처럼 전신의 균형과 손발의 목표 위치를 함께 조절하도록 두 종류의 토큰을 학습하고, 서로 다른 과제를 같은 명령 형식으로 실행한다.

## 1. 자료 정보 (Document Information)

| 항목 | 내용 |
|---|---|
| 저자 | Zhengyi Luo 외 41명, NVIDIA |
| 문서 | [SuperSONIC 기술 보고서 v0](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf), 2026년 12월 18일, 123쪽 |
| 연계 자료 | [프로젝트 페이지](https://nvlabs.github.io/SuperSONIC/), `sources/nvlabs-2026-supersonic-scaling-and-unifying-perceptive.md` |
| 구성 | 2~3절 목표와 데이터, 4~6절 모델과 학습, 7절 평가, 부록 B~H 생성 및 실행 조건 |

## 2. 주요 기여 (Key Contributions)

humanoid는 사람과 비슷한 몸 구조로 사람용 공간에서 움직이는 로봇이다. SuperSONIC은 humanoid가 참조 자세를 시간 순서대로 따라가는 motion tracking에 손과 몸이 도달해야 할 위치를 추가했다.

1. System 0는 몸 전체를 함께 움직이는 whole-body control을 담당한다. 현재 자세가 달라져도 손은 손잡이에 닿고 발은 계단의 정해진 지점을 딛도록 학습한다.
2. System 1의 policy는 카메라 영상과 몸 상태, 목표로부터 이후에 실행할 명령을 정하는 함수다. 서로 다른 방식으로 학습한 두 모델이 동일한 하위 컨트롤러를 이용한다.
3. System 2는 자연어 지시문(instruction), 지도, 이전 실행 결과를 근거로 다음 스킬과 대상을 정한다. 사람에게 제공한 인터페이스를 그대로 사용한다.

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

### 데이터와 공통 표현

| 학습 대상 | 자료 | 시간과 규모 |
|---|---|---|
| System 0 | 일반 동작, 집기와 놓기, 지형 통과, 환경과 상호작용 | 참조 클립 1,442,473개, 약 3,328시간 |
| System 1의 실제 시연 데이터(demonstration) | 집기와 놓기, 열기와 닫기 | 각각 1,257.4시간과 210.1시간 |
| System 1의 합성 자료 | 집기, 지형, 이동 | 각각 5,425.9시간, 1,813시간, 1,589시간 |
| 대화형 조작과 복귀 | 조향 및 일어서기 | 170.5시간 |

그림 3의 원호는 학습 표본을 뽑는 비율이다. 예를 들어 System 0에서 의자, 서랍, 문, 냉장고에 해당하는 자료는 약 5.4시간이지만 전체 환경의 25%를 쓴다. 합성 자료는 물리 실행을 먼저 검증하고 같은 실행을 여러 배경에 재생한다. 지형의 경우 84,000개 경로를 각각 15번 렌더링한다.

이전 컨트롤러로 수집한 실제 시연이 약 90%다. 새 컨트롤러가 기록된 몸 상태에서 이전과 같은 관절 토크를 내도록 motion token을 최적화한다. 같은 교란을 줬을 때 두 출력의 변화량도 맞춘다. 물체 30개로 시험한 탁자 집기에서 직접 재인코딩은 63.3%, 원래 컨트롤러는 86.7%, 토큰을 조정한 두 컨트롤러는 각각 86.7%와 96.7%였다(그림 28, 표 11).

### 제어기와 상위 모델

System 0의 제어 디코더는 64차원 motion token과 32차원 intention token 및 10단계에 걸친 몸 상태를 받는다. 양손의 목표 자세는 현재 손 기준으로 0.2초 간격, 신체 14곳의 목표 위치는 현재 골반과 방향 기준으로 0.1초 간격으로 각각 10개를 쓴다. 그리퍼를 실제로 여닫는 두 폭 명령은 관절 29개의 목표와 따로 보낸다.

Isaac Lab에서 GPU 256개로 환경 524,288개를 함께 실행했다. 일곱 과제별로 미래 점수를 추정하는 critic을 두고 PPO로 공통 컨트롤러를 갱신한다. 로봇과 사람의 대응 동작을 맞추는 손실과 토큰별 복원 손실을 함께 적용한다(식 1~4).

| System 1 구현 | 1.6초 분량인 80단계 생성 방법 |
|---|---|
| GR00T 2 Lightning | 20억 파라미터 Cosmos Predict 2.5가 미래 영상의 압축 표현과 명령을 함께 복원한다. 명령은 미래 영상 정보를 참조한다 |
| Qwen3.5-9B | 20단계의 몸 토큰과 양쪽 그리퍼 사건 토큰 2개를 동시에 예측하고 이 과정을 네 번 반복한다 |

지도학습(supervised learning)에서 시간에 따라 바뀌는 intention token 정답은 지형 통과에 사용한다. 다른 시각 과제는 고정값을 쓴다. 강화학습(reinforcement learning)으로 System 1을 추가 훈련할 때도 System 0는 고정한다.

GRPO는 같은 초기 상태와 목표에서 여러 번 실행하고 최종 점수를 그룹 평균과 비교한다. 자기회귀 모델은 실제 실행한 토큰의 로그 확률을 사용한다. Flow-GRPO는 잡음을 줄이는 중간 단계에 걸쳐 명령 간 영향이 남으므로 마지막 단계에서만 미실행 부분을 제외한다. 1회 갱신에 20,736건씩 총 2,073,600건을 배정했다(부록 E.1).

### 실제 실행

지시문에 화면 속 한 점을 더하면 집을 물체, 물체를 놓을 위치, 손잡이나 이동 목적지를 가리킬 수 있다. 사람이나 System 2가 점을 정하면 TAPNext++가 따라간다. 계단은 개별 발 디딤 위치를 지정하지 않는다.

부록 F에서 카메라는 30 Hz, 점 추적기는 최대 10 Hz로 동작한다. System 1은 물체 조작과 이동에서 1 Hz, 지형과 조이스틱에서 2.5 Hz로 계획을 요청받는다. 새 계획이 도착하면 추론 중 지난 단계를 건너뛰고 50 Hz로 실행한다. 기기 통신은 500 Hz다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

### 참조를 직접 입력한 시험

학습에서 제외한 PHUMA 73,076개와 LAFAN1 823개의 완주율은 95.2%와 88.2%였다. 완주한 기록에서 골반 기준 관절 위치 오차는 각각 29.9 mm와 28.4 mm였다(표 2).

| 학습 클립 시험 | 전역 목표 포함 | 전역 목표 제외 | 전역 목표를 주고 손 목표만 제외 |
|---|---|---|---|
| 일반 동작 | 99.5% | 99.5% | 해당 없음 |
| 집기와 놓기 | 73.1% | 72.5% | 53.9% |
| 지형 전체 | 99.3% | 97.7% | 해당 없음 |
| 긴 지형 1,024개 | 77.3% | 30.3% | 해당 없음 |
| 의자 앉기 | 99.7% | 99.2% | 해당 없음 |
| 서랍 열기 | 94.1% | 94.1% | 52.0% |
| 방문 열기 | 100% | 100% | 36.0% |
| 냉장고 열기 | 100% | 100% | 90.0% |

손 목표를 생략한 조건은 학습 중에 없었다. 집기와 놓기에서는 평가할 때만 물체와 탁자를 배치하고 로봇과 탁자 사이의 접촉을 비활성화했다(표 3, 부록 H.2).

### 시뮬레이션과 실제 로봇

| Flow-GRPO 평가 | 학습 전 | 학습 후 |
|---|---|---|
| 일반 계단 완주 | 99.3% | 99.8% |
| 넓은 계단, 곡선 계단, 연석 완주 | 78.5% | 90.9% |
| 전체 지형 엄격 판정 | 68.56% | 82.11% |
| 이동 | 99.12% | 99.95% |
| 집기 | 82.7% | 86.8% |
| 놓기 | 77.7% | 96.1% |

모의 바닥 놓기는 66.6%에서 96.4%로 개선됐다. 엄격한 지형 평가에서 의도치 않은 몸 접촉은 1,109건에서 333건으로 줄었지만 불안정한 착지는 1,179건에서 1,527건으로 늘었다(표 5, 41). 조이스틱 보행의 평균 상대 속도 오차는 SONIC 36%, SuperSONIC 5%였고 누운 자세에서 일어서기는 각각 0/40회와 40/40회였다.

| Unitree G1 시험 | 결과 | 조건 |
|---|---|---|
| 탁자, 바닥, 여러 받침면 집기 | 94%, 78%, 87% | 각각 100회, 최초 시도 후 자율 재시도 최대 2회 |
| 놓기와 열기 | 88%, 78% | 100회와 105회, 같은 재시도 조건 |
| 실험실과 현장 계단 | 99/100회, 171/176회 | 한 번에 전 구간을 통과해야 한다 |
| 이동 | 178/184회 | 목표에서 1.7 m 이내 정지, 중대 충돌과 5초 초과 정지 없음 |

상위 모델은 미리 스캔한 공간에서 다음 스킬을 고른다. GPT-6 Astra는 7.5분에 배달 5건, Skydive는 7.7분에 분류 6건을 완료했다. 두 경우 모두 한 번의 연속 시연이다(7.4절).

## 5. 한계와 향후 과제 (Limitations and Future Work)

저자들은 긴 작업 중 과거 상호작용을 기억하고 계획을 갱신하는 문제, 시야가 가려진 좁은 공간에서의 정밀한 제어, 양손과 여러 물체의 동시 접촉을 후속 과제로 제시한다. 모의 이동 시험은 보행자가 없는 경로를 사용했고 장면 109개 중 78개를 추가 학습에도 썼다. 실제 이동의 반복 시험은 두 방에 한정된다.

## 6. 관련 연구 (Related Work)

- [[physical-ai/luo-2025-sonic-supersizing-motion-tracking|SONIC]]에서 물려받은 몸 동작 표현에 접촉 목표를 추가했다.
- [[physical-ai/nvlabs-gr00t-wholebodycontrol|GR00T-WholeBodyControl]]은 앞선 SONIC의 구현과 배포 구성을 담는다.

## 7. 용어집 (Glossary)

| 용어 | 뜻 |
|---|---|
| motion token | 몸 동작을 표현하는 32차원 벡터 두 개 |
| intention token | 손과 신체 부위 목표 및 그리퍼 상태를 담는 32차원 벡터 |
| global link trajectory | 세계 좌표에 고정한 14개 부위의 목표 위치를 현재 골반 기준으로 표현한 시계열 |
| motion retokenization | 컨트롤러가 달라져도 기록된 토크와 교란 반응을 재현하도록 토큰을 다시 맞추는 과정 |
| grouped autoregression | 한 묶음 안에서 병렬로 예측하고 다음 묶음에서 앞선 결과를 참조하는 생성 방식 |
| Flow-GRPO | 명령을 복원하는 각 단계의 확률 밀도를 이용하는 추가 학습법 |

## 8. 그림 후보 (Figure Candidates)

| id | page | caption | strategy | 추천 |
|---|---|---|---|---|
| fig01 | 4 | G1의 단차 통과, 문 열기, 물체 운반 사례 | caption-region | 보관 |
| fig02 | 5 | 같은 화면에서 지시문과 표식으로 서로 다른 과제를 지정하는 방법 | caption-region | 보관 |
| fig03 | 6 | 두 학습 단계의 데이터 시간과 표본 추출 비중 | caption-region | ★ 위키에 수록 |
| fig04 | 7 | 높이가 다른 물체를 집어 여러 받침면에 놓는 과정과 물체 종류 | caption-region | 보관 |
| fig05 | 8 | 서랍과 여닫이문을 조작하는 동작과 설비 모형 | caption-region | 보관 |
| fig06 | 9 | 연석부터 경사로까지 지형별 동작과 바닥 형상 | caption-region | 보관 |
| fig07 | 10 | 조작자 동작, 로봇 상태와 카메라 영상을 함께 기록하는 경로 | caption-region | ★ 위키에 수록 |
| fig08 | 10 | 냉장 진열대에서 촬영한 하나의 기록을 네 스킬로 분할한 시간표 | caption-region | ★ 위키에 수록 |
| fig09 | 11 | 핵심 프레임에 지정한 물체와 손잡이 표식의 이동 | caption-region | 보관 |
| fig10 | 12 | 경로와 물체를 맞춘 뒤 물리 실행을 검증하고 영상을 만드는 과정 | caption-region | ★ 위키에 수록 |
| fig11 | 12 | 라디오와 손가락의 간격 조절부터 들어 올린 뒤의 하중 시험까지 | caption-region | ★ 위키에 수록 |
| fig12 | 13 | 다섯 물체를 집을 때의 손목 굽힘과 회전 각도 | caption-region | 보관 |
| fig13 | 14 | 같은 라디오를 집는 동작의 배경 변화와 다양한 받침면 | caption-region | 보관 |
| fig14 | 15 | 계단 모서리와 발의 간격을 맞추고 첫발을 바꿔 만든 오르기 동작 | caption-region | ★ 위키에 수록 |
| fig15 | 16 | 직선과 곡선 계단, 높은 단과 연석에서의 발 위치 | caption-region | 보관 |
| fig16 | 17 | 스캔과 재구성, 직접 제작과 언어 모델 생성으로 확보한 장면 | caption-region | 보관 |
| fig17 | 18 | 보행자와 장애물의 위치에 따른 실내외 이동 경로 | caption-region | 보관 |
| fig18 | 19 | 물체를 들고 걷는 방향별 클립 수의 증강 전후 비교 | caption-region | 보관 |
| fig19 | 20 | 걷기에 물체를 든 팔 자세를 결합하고 좌우를 바꾸는 방법 | caption-region | 보관 |
| fig20 | 21 | 전신 동작과 접촉 목표를 별도로 압축해 관절 목표를 만드는 제어기 | caption-region | ★ 위키에 수록 |
| fig21 | 24 | 네 과제군에서 한 제어기가 참조 동작을 따라가는 모습 | caption-region | 보관 |
| fig22 | 26 | 미래 영상과 전신 명령을 함께 예측하는 flow matching 구조 | caption-region | ★ 위키에 수록 |
| fig23 | 27 | Qwen이 텍스트 한 토큰 또는 전신 명령 한 묶음을 생성하는 경로 | caption-region | ★ 위키에 수록 |
| fig24 | 29 | 언어로 지정한 달리기, 회전과 쪼그리기 | caption-region | 보관 |
| fig25 | 29 | 같은 조향 명령에 서로 다른 팔과 무릎 자세를 결합한 결과 | caption-region | 보관 |
| fig26 | 30 | 방향과 자세를 따로 지정한 보행 및 누운 상태에서 일어나기 | caption-region | ★ 위키에 수록 |
| fig27 | 31 | 머리 카메라에서 물체와 목적지를 추적하는 십자선 | caption-region | ★ 위키에 수록 |
| fig28 | 32 | 기존 제어기의 토크 반응에 맞춰 새 토큰을 찾기 전후의 골반 경로 | caption-region | ★ 위키에 수록 |
| fig29 | 33 | 시뮬레이터에서 실행 결과를 다시 학습에 반영하는 과정 | caption-region | 보관 |
| fig30 | 34 | 같은 시작 상태에서 여러 발 디딤과 접근 경로를 시도한 예 | caption-region | ★ 위키에 수록 |
| fig31 | 35 | 학습 중 계단, 이동, 집기와 놓기의 성공 판정 | caption-region | 보관 |
| fig32 | 37 | 공간 메모리와 실행 기록을 이용해 소파 옆 경유지를 선택하는 과정 | caption-region | ★ 위키에 수록 |
| fig33 | 38 | 다섯 과제에서 Flow-GRPO 적용 전후의 성공률과 개선 폭 | caption-region | ★ 위키에 수록 |
| fig34 | 40 | 학습 전후 발끝 접촉, 통로 여유 공간과 상자를 놓은 지점 비교 | caption-region | ★ 위키에 수록 |
| fig35 | 41 | 같은 모델로 실제 환경에서 물체를 다루고 장애물과 계단을 통과한 사례 | caption-region | ★ 위키에 수록 |
| fig36 | 42 | 병과 장난감 운반, 서랍과 방문 열기의 시간 순서 | caption-region | 보관 |
| fig37 | 43 | 실내외 계단과 높은 단을 통과하는 G1 | caption-region | 보관 |
| fig38 | 43 | 표지판과 기둥 및 가구 사이를 지나는 실제 보행 | caption-region | 보관 |
| fig39 | 45 | 다섯 건의 배달과 여섯 물체 분류를 수행한 두 연속 시연 | caption-region | ★ 위키에 수록 |
| fig40 | 57 | 스킬별 영상 적합성을 평가하는 27개 검사 항목 | caption-region | 보관 |
| fig41 | 58 | 시연 구간의 품질을 검토하는 시각 언어 모델용 프롬프트 | caption-region | 보관 |
| fig42 | 63 | 그리퍼를 닫기 직전의 측정 자세와 모의 자세 | caption-region | 보관 |
| fig43 | 65 | 학습 물체 821종 가운데 100종의 모습 | caption-region | 보관 |
| fig44 | 67 | 바닥 물체를 향한 몸 회전과 측면 뻗기 | caption-region | 보관 |
| fig45 | 68 | 손의 경로를 고정한 채 물체를 놓을 위치를 탐색한 예 | caption-region | 보관 |
| fig46 | 72 | 머리와 오른쪽 손목에서 동시에 본 집기 동작 | caption-region | 보관 |
| fig47 | 73 | 배경과 받침면에 따른 모의 집기 영상 | caption-region | 보관 |
| fig48 | 76 | 발이 높은 단의 가장자리를 피하도록 경계를 조정하는 과정 | caption-region | 보관 |
| fig49 | 79 | 긴 계단에서 옆으로 밀린 뒤 원래 경로로 복귀한 예 | caption-region | 보관 |
| fig50 | 80 | 같은 하강 동작을 폭과 난간이 다른 세 계단에서 재생한 모습 | manual | ★ 위키에 수록 |
| fig51 | 81 | 머리 카메라에 들어오는 계단과 단차의 경계 | caption-region | 보관 |
| fig52 | 82 | 계단 통과와 균형 회복을 학습하는 시점별 영상 | caption-region | 보관 |
| fig53 | 83 | 장면 준비와 장애물 배치부터 보행 생성까지의 과정 | caption-region | 보관 |
| fig54 | 85 | 이동 학습 장면 11개 계열의 시각적 차이 | caption-region | 보관 |
| fig55 | 86 | 충돌용 형상과 이동 가능 영역 및 렌더링한 장면 | caption-region | 보관 |
| fig56 | 87 | 통로 장애물, 손에 든 물건과 보행자 모형 | caption-region | 보관 |
| fig57 | 87 | 같은 장애물 여덟 종류에 적용한 외관 변화 | caption-region | 보관 |
| fig58 | 88 | 보행자를 만나 기다리거나 비켜 가는 상황 | caption-region | 보관 |
| fig59 | 89 | 출입구와 경사로 통과 및 몸을 낮추는 짧은 경로 | caption-region | 보관 |
| fig60 | 90 | 통로 폭과 보행자를 고려해 이동 시연을 다시 계획하는 다섯 단계 | caption-region | ★ 위키에 수록 |
| fig61 | 93 | 능동적으로 목을 움직일 때 머리 카메라에 보이는 범위 | caption-region | 보관 |
| fig62 | 96 | BONES에서 조이스틱 제어용 보행을 고른 기준 | caption-region | 보관 |
| fig63 | 110 | 균형 상실과 시간 초과 등 학습 실패 조건을 재현한 장면 | caption-region | 보관 |
| fig64 | 111 | 계단에서 발바닥 지지, 미끄러짐과 착지 오류를 판별하는 예 | caption-region | 보관 |
| fig65 | 113 | 목표 선택과 점 추적에서 관절 제어까지의 통신 주기 | caption-region | 보관 |
| fig66 | 114 | 공유 메모리로 연결된 50 Hz 제어와 500 Hz 기기 통신 | caption-region | ★ 위키에 수록 |
| fig67 | 115 | 파란 손가락 부품을 장착한 선형 그리퍼 | caption-region | 보관 |
| fig68 | 116 | 머리 외장을 장착하기 전후의 목 구동부 | caption-region | 보관 |
| fig69 | 123 | 실제 이동 평가에 쓴 두 방의 사진과 출발점 및 목표 배치 | caption-region | ★ 위키에 수록 |
| tab01 | 23 | 과제별 손과 몸 목표 입력 확률 및 물체 움직임 평가 | table-region | 보관 |
| tab02 | 37 | 학습에서 제외한 두 데이터셋의 완주율과 관절 위치 오차 | table-region | 보관 |
| tab03 | 38 | 일곱 과제에서 전역 목표와 손 목표가 성공률에 미치는 영향 | table-region | 보관 |
| tab04 | 39 | 문과 경사로를 통과할 때의 충돌 및 주저 횟수 | table-region | 보관 |
| tab05 | 39 | 착지와 방향 및 접촉을 포함한 엄격한 지형 평가 | table-region | 보관 |
| tab06 | 41 | 조이스틱 속도 오차, 다리 충돌, 일어서기와 자세 유지 비교 | table-region | 보관 |
| tab07 | 42 | 실제 물체 집기, 놓기와 열기의 시험 횟수와 성공률 | table-region | 보관 |
| tab08 | 43 | 실험실 계단 폭 다섯 조건에서의 완주 결과 | table-region | 보관 |
| tab09 | 43 | 현장 계단에서 한 번에 전 구간을 통과한 비율 | table-region | 보관 |
| tab10 | 44 | 실제 두 방에서 조명별 이동 성공률과 충돌 수 | table-region | 보관 |
| tab11 | 61 | 물체 30개로 비교한 제어기 교체와 토큰 재구성의 효과 | table-region | 보관 |
| tab12 | 61 | 모의 시연의 과제별 개수와 시간 | table-region | 보관 |
| tab13 | 64 | 집기 과정의 관절별 제어 계수와 마찰 범위 | table-region | 보관 |
| tab14 | 66 | 손 이동과 몸 회전에 적용한 동작 편집 후보 | table-region | 보관 |
| tab15 | 69 | 모의 집기를 채택하는 단계별 조건 | table-region | 보관 |
| tab16 | 71 | 렌더러별 광원 및 재질 설정 | table-region | 보관 |
| tab17 | 73 | 받침면과 장면 계열별 집기 학습 자료 분포 | table-region | 보관 |
| tab18 | 74 | 학습에 채택한 네 가지 동작 수정 방식의 비중 | table-region | 보관 |
| tab19 | 77 | 지형 통과를 학습할 때 바꾼 마찰과 힘의 범위 | table-region | 보관 |
| tab20 | 78 | 일반 계단 시연을 제외하는 발 접촉 및 자세 조건 | table-region | 보관 |
| tab21 | 81 | 지형 종류와 오르내리는 방향별 학습 자료 수 | table-region | 보관 |
| tab22 | 84 | 이동용 장면 계열별 개수와 면적 | table-region | 보관 |
| tab23 | 92 | 이동 경로의 검증 통과와 탈락 사유 | table-region | 보관 |
| tab24 | 94 | 이동 시나리오와 장면 계열별 구성비 | table-region | 보관 |
| tab25 | 96 | 조이스틱 제어용 원본과 증강 자료의 규모 | table-region | 보관 |
| tab26 | 97 | 전신 컨트롤러 학습에 사용한 참조 동작 출처 | table-region | 보관 |
| tab27 | 99 | 제어기 인코더와 디코더의 입출력 차원 | table-region | 보관 |
| tab28 | 100 | 전신 컨트롤러 강화학습 설정과 보조 손실 가중치 | table-region | 보관 |
| tab29 | 101 | 과제별 학습 환경 배분과 입력 조건 | manual | 보관, 101쪽에서 영역 재지정 |
| tab30 | 101 | 제어기 훈련 중 과제를 조기에 종료하는 기준 | table-region | 보관 |
| tab31 | 102 | 공통 motion tracking과 과제별 접촉에 부여하는 점수 | manual | 보관, 102쪽에서 영역 재지정 |
| tab32 | 103 | 제어기 훈련에서 변화시킨 물성과 센서 오차 | table-region | 보관 |
| tab33 | 105 | 그리퍼의 초기 상태와 전환 시점에 따른 사건 토큰 | table-region | 보관 |
| tab34 | 106 | Qwen 갱신 한 번에 사용하는 과제별 표본 수 | table-region | 보관 |
| tab35 | 107 | 여러 과제의 시도 수와 과제별 기여도 분배 | table-region | 보관 |
| tab36 | 107 | 조명, 렌즈와 카메라 위치 변경 범위 | table-region | 보관 |
| tab37 | 108 | 로봇 물성과 초기 자세의 무작위화 | table-region | 보관 |
| tab38 | 108 | 계단 및 탁자의 형상과 출발 위치 범위 | table-region | 보관 |
| tab39 | 109 | 과제 종료 시 성공과 실패 유형별 점수 | table-region | 보관 |
| tab40 | 112 | 모의 시험의 높이와 거리 및 유지 시간 기준 | table-region | 보관 |
| tab41 | 113 | 특수 지형과 받침면별 추가 학습 전후 비교 | table-region | 보관 |
| tab42 | 117 | motion tracking 평가에 적용한 환경과 종료 설정 | table-region | 보관 |
| tab43 | 118 | 학습과 겹치는 데이터에서의 지역 좌표 추적 결과 | table-region | 보관 |
| tab44 | 119 | PHUMA 구성 자료별 성공률과 위치 오차 | table-region | 보관 |
| tab45 | 119 | LAFAN1 동작 종류별 완주율 | table-region | 보관 |
| tab46 | 119 | 학습 자료 전체에서 명령 종류별 추적 결과 | table-region | 보관 |
| tab47 | 121 | 과제별 평가 클립과 물체 이동 성공 조건 | table-region | 보관 |
| tab48 | 122 | 여러 과제를 평가할 때의 초기 상태와 물성 설정 | table-region | 보관 |
| tab49 | 122 | 긴 지형 구간 및 의자 앉기에서 전역 목표의 효과 | table-region | 보관 |
