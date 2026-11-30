---
title: "[Physical AI Seminar] C03-S03: 3D Diffusion Policy (DP3) + iDP3"
type: video
year: 2026
category: physical-ai
raw_path: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3.md
raw_filename: "dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3.md"
source_collection: external
channel: "서울대학교 산업공학과 DSBA 연구실"
presenter: "임훈 박사과정"
url: "https://www.youtube.com/watch?v=LIMwuvrUOf0"
upload_date: "2026-11-30"
duration: "PT35M7S"
tags: [physical-ai, imitation-learning, 3d-perception, humanoid]
caption_source: "YouTube 한국어 자동 자막 (ko-orig, json3)"
figures:
  - id: slide03
    label: Slide 3
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide03.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide03.png
    timestamp: "01:22"
    strategy: keyframe
    caption: "두 논문의 입력 표현 변화와 고정 카메라 및 머리 카메라 실험 장면"
    curated: false
  - id: slide04
    label: Slide 4
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide04.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide04.png
    timestamp: "01:59"
    strategy: keyframe
    caption: "단일 시점 point cloud를 64차원 특징으로 압축해 조건으로 쓰는 DP3 개요"
    curated: false
  - id: slide05
    label: Slide 5
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide05.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide05.png
    timestamp: "02:41"
    strategy: keyframe
    caption: "iDP3의 요약 수치와 humanoid 시스템 구성"
    curated: false
  - id: slide07
    label: Slide 7
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide07.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide07.png
    timestamp: "03:33"
    strategy: keyframe
    caption: "observation을 조건으로 노이즈에서 action sequence를 반복 정제하는 Diffusion Policy 흐름"
    curated: true
  - id: slide08
    label: Slide 8
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide08.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide08.png
    timestamp: "04:34"
    strategy: keyframe
    caption: "시연 수에 따른 2D 이미지 기반 policy의 성공률 곡선과 한계"
    curated: false
  - id: slide09
    label: Slide 9
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide09.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide09.png
    timestamp: "05:23"
    strategy: keyframe
    caption: "RGB-D, point cloud, voxel의 차이와 색 유무에 따른 point cloud 예시"
    curated: true
  - id: slide10
    label: Slide 10
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide10.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide10.png
    timestamp: "06:14"
    strategy: keyframe
    caption: "depth에서 point cloud와 3D encoder를 거쳐 Diffusion Policy로 이어지는 DP3의 가설"
    curated: false
  - id: slide13
    label: Slide 13
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide13.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide13.png
    timestamp: "08:01"
    strategy: keyframe
    caption: "MetaWorld Reach에서 시연 5개로 학습한 네 방법의 목표 도달 성공 위치"
    curated: true
  - id: slide14
    label: Slide 14
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide14.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide14.png
    timestamp: "08:55"
    strategy: keyframe
    caption: "crop, FPS, 점별 MLP, max pooling으로 64차원 특징을 만드는 DP3 Perception"
    curated: true
  - id: slide15
    label: Slide 15
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide15.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide15.png
    timestamp: "10:18"
    strategy: keyframe
    caption: "원래 action을 복원하는 학습과 DDIM 10회 추론, 4 step 예측 후 3 step 실행"
    curated: true
  - id: slide16
    label: Slide 16
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide16.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide16.png
    timestamp: "11:33"
    strategy: keyframe
    caption: "시뮬레이션 72개 작업과 실제 로봇 4개 작업의 실험 설정"
    curated: false
  - id: slide17
    label: Slide 17
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide17.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide17.png
    timestamp: "12:39"
    strategy: keyframe
    caption: "10개 도메인 묶음별 DP3와 이미지 Diffusion Policy의 성공률"
    curated: true
  - id: slide18
    label: Slide 18
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide18.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide18.png
    timestamp: "13:49"
    strategy: keyframe
    caption: "10개 작업에서 시연 1개부터 50개까지 늘렸을 때의 성공률 곡선"
    curated: true
  - id: slide19
    label: Slide 19
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide19.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide19.png
    timestamp: "14:43"
    strategy: keyframe
    caption: "Franka 팔과 Allegro hand로 수행한 실제 로봇 작업 4종의 진행 과정"
    curated: false
  - id: slide20
    label: Slide 20
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide20.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide20.png
    timestamp: "15:15"
    strategy: keyframe
    caption: "실제 로봇 4개 작업에서 DP3, 이미지 DP, depth DP의 성공률"
    curated: true
  - id: slide21
    label: Slide 21
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide21.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide21.png
    timestamp: "16:07"
    strategy: keyframe
    caption: "새 위치 5곳과 새 색 5개에 대한 일반화 시험 결과"
    curated: false
  - id: slide22
    label: Slide 22
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide22.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide22.png
    timestamp: "16:45"
    strategy: keyframe
    caption: "새 물체 5개와 새 viewpoint 3개에 대한 일반화 시험 결과"
    curated: true
  - id: slide23
    label: Slide 23
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide23.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide23.png
    timestamp: "17:30"
    strategy: keyframe
    caption: "여섯 작업에서 입력 표현 6종을 비교한 성공률 표"
    curated: true
  - id: slide24
    label: Slide 24
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide24.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide24.png
    timestamp: "18:33"
    strategy: keyframe
    caption: "crop, LayerNorm, sample prediction 등 설계 요소를 하나씩 뺀 ablation 결과"
    curated: true
  - id: slide26
    label: Slide 26
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide26.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide26.png
    timestamp: "19:31"
    strategy: keyframe
    caption: "단일 장면에서 학습해 다양한 장면에 배치하는 iDP3 시스템 구성"
    curated: true
  - id: slide27
    label: Slide 27
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide27.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide27.png
    timestamp: "20:05"
    strategy: keyframe
    caption: "teleoperation 범위, 일반화 항목, 실제 평가 episode 수를 비교한 관련 연구 표"
    curated: false
  - id: slide28
    label: Slide 28
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide28.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide28.png
    timestamp: "20:43"
    strategy: keyframe
    caption: "고정 tabletop과 humanoid에서 달라지는 카메라 및 데이터 조건"
    curated: true
  - id: slide29
    label: Slide 29
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide29.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide29.png
    timestamp: "21:51"
    strategy: keyframe
    caption: "한 장면 수집과 학습 후 처음 보는 장면에 배치하는 연구 목표"
    curated: false
  - id: slide30
    label: Slide 30
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide30.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide30.png
    timestamp: "22:31"
    strategy: keyframe
    caption: "세 가지 문제와 대응 설계를 짝지은 iDP3 방법 개요"
    curated: false
  - id: slide31
    label: Slide 31
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide31.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide31.png
    timestamp: "23:23"
    strategy: keyframe
    caption: "camera frame 좌표와 voxel sampling, uniform sampling으로 4096점을 만드는 과정"
    curated: true
  - id: slide32
    label: Slide 32
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide32.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide32.png
    timestamp: "24:49"
    strategy: keyframe
    caption: "pyramid convolutional encoder와 16 step 목표 관절 위치 예측 구조"
    curated: true
  - id: slide33
    label: Slide 33
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide33.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide33.png
    timestamp: "26:03"
    strategy: keyframe
    caption: "humanoid의 Pick&Place, Pour, Wipe 작업과 소량 시연 실험 설정"
    curated: false
  - id: slide34
    label: Slide 34
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide34.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide34.png
    timestamp: "27:12"
    strategy: keyframe
    caption: "학습 장면 네 조건에서 baseline별 성공 횟수와 시도 횟수"
    curated: true
  - id: slide35
    label: Slide 35
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide35.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide35.png
    timestamp: "28:16"
    strategy: keyframe
    caption: "입력 점 수 1024개부터 8192개까지의 성공 횟수 비교"
    curated: false
  - id: slide36
    label: Slide 36
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide36.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide36.png
    timestamp: "29:02"
    strategy: keyframe
    caption: "시각 encoder 구성 네 가지에 따른 성공 횟수 비교"
    curated: false
  - id: slide37
    label: Slide 37
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide37.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide37.png
    timestamp: "29:48"
    strategy: keyframe
    caption: "prediction horizon 4 step부터 32 step까지의 성공 횟수 비교"
    curated: true
  - id: slide38
    label: Slide 38
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide38.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide38.png
    timestamp: "30:42"
    strategy: keyframe
    caption: "학습 장면과 새 물체, 새 시점, 새 장면에서 iDP3와 이미지 DP 비교"
    curated: true
  - id: slide39
    label: Slide 39
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide39.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide39.png
    timestamp: "31:43"
    strategy: keyframe
    caption: "카메라가 크게 움직여도 물체를 잡는 iDP3와 실패하는 이미지 DP"
    curated: true
  - id: slide40
    label: Slide 40
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide40.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide40.png
    timestamp: "32:30"
    strategy: keyframe
    caption: "물체 일반화 시험에 쓴 학습하지 않은 컵과 병"
    curated: false
  - id: slide41
    label: Slide 41
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide41.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide41.png
    timestamp: "33:07"
    strategy: keyframe
    caption: "여러 장면에서의 iDP3 실행 예와 이미지 DP의 떨림 및 놓침 사례"
    curated: true
  - id: slide43
    label: Slide 43
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide43.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide43.png
    timestamp: "33:56"
    strategy: keyframe
    caption: "두 논문의 결론과 발표자 의견"
    curated: false
---

## 한 줄 요약 (One-line Summary)

DP3는 Diffusion Policy의 action 생성 구조를 유지한 채 시각 입력을 색 없는 단일 시점 point cloud와 작은 MLP encoder로 바꿔 적은 시연 데이터(demonstration)로 높은 성공률을 얻었고, iDP3는 이 방법을 humanoid의 머리 카메라 환경으로 옮기기 위해 camera frame 좌표, 4096점 입력, pyramid convolutional encoder, 16 step 예측을 결합했다.

## 1. 자료 정보 (Document Information)

서울대학교 산업공학과 DSBA 연구실 임훈 박사과정의 35분 7초 발표다. 커리큘럼 3장 "Action 생성 도구"의 3회차(C03-S03)에 해당한다. 다루는 논문은 Ze et al.의 "3D Diffusion Policy"(RSS 2024)와 "Generalizable Humanoid Manipulation with 3D Diffusion Policies"(IROS 2025)다. [세미나 영상](https://www.youtube.com/watch?v=LIMwuvrUOf0)

| 구간 | 주제 |
|---|---|
| 00:00부터 | 두 논문의 공통 질문과 개요 |
| 약 03:30부터 | Diffusion Policy의 action 생성, 2D 이미지 입력의 한계, 3D 표현의 종류 |
| 약 07:00부터 | DP3의 Perception과 Decision 구조 |
| 약 11:30부터 | DP3의 시뮬레이션, 시연 수, 실제 로봇, 일반화, 표현 비교, ablation |
| 약 19:30부터 | humanoid로 옮길 때 달라지는 조건과 iDP3의 설계 |
| 약 26:00부터 | iDP3의 학습 장면 성능, ablation, 일반화 |
| 약 33:50부터 | 결론과 발표자 의견 |

## 2. 주요 기여 (Key Contributions)

- DP3는 depth를 world 좌표의 point cloud로 바꾸고 작업 공간 밖의 점을 잘라낸 뒤, 512개 또는 1024개 점을 작은 MLP로 64차원 특징 하나에 압축해 Diffusion Policy의 조건으로 쓴다. 대규모 3D pre-training 모델은 쓰지 않는다.
- 시뮬레이션 72개 작업 평균 성공률은 DP3 74.4%, 이미지 Diffusion Policy 59.8%였고, 실제 로봇 4개 작업은 시연 40개로 각각 85%와 35%였다. depth를 이미지 형태로 쓴 DP는 20%였다.
- iDP3는 humanoid에서 카메라가 움직이는 문제를 world 좌표 정렬과 수동 crop 없이 camera frame point cloud를 그대로 쓰는 방식으로 다룬다. crop이 없어진 장면을 담기 위해 점을 4096개로 늘리고 pyramid convolutional encoder와 16 step prediction horizon을 적용했다.
- 한 장면에서 수집한 데이터로 학습한 iDP3는 새 물체, 새 시점, 새 장면(주방)에서 각 10회 중 9회 성공했고, R3M을 fine-tuning한 이미지 DP는 0회에서 3회 성공했다.

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

### Diffusion Policy의 기본 구조

Diffusion Policy는 카메라 observation과 로봇 상태를 조건으로 앞으로 실행할 action sequence를 생성한다. 학습에서는 시연 데이터의 action sequence에 노이즈를 섞고 observation을 보고 그 노이즈를 제거하도록 배운다. 실행에서는 무작위 노이즈에서 denoising을 반복해 action sequence를 만들고 앞부분만 실행한 뒤 새 observation으로 다시 예측한다. 발표자는 이를 receding horizon 제어라고 부른다.

### DP3의 Perception

| 단계 | 처리 |
|---|---|
| 좌표 변환 | 카메라 내부, 외부 파라미터로 depth를 world 좌표의 점으로 옮긴다 |
| crop | 작업 공간에 고정한 상자 밖의 점을 제거한다 |
| FPS | 서로 멀리 떨어진 점을 차례로 골라 512개 또는 1024개로 줄인다 |
| 점별 MLP | 각 점의 XYZ에 같은 MLP(3→64→128→256, LayerNorm, ReLU)를 적용한다. RGB는 쓰지 않는다 |
| max pooling | 점 순서와 무관하게 전체 특징 하나로 합친다 |
| projection | 64차원으로 줄여 policy에 전달한다 |

encoder는 policy와 함께 action 학습 손실로 최적화된다.

### DP3의 Decision

- 학습 diffusion timestep은 100개다. DP3는 더해진 노이즈 대신 노이즈가 없는 원래 action을 직접 예측하는 sample prediction을 쓴다. 논문은 고차원 action 생성에 더 낫고 수렴이 빠르다고 설명한다.
- 추론은 Gaussian 노이즈에서 시작해 DDIM denoising을 10회 반복한다.
- observation은 최근 2 step, 예측은 4 step, 실행은 3 step이다. denoising 10회는 action sequence 하나를 계산하는 반복 횟수이며 로봇이 10번 움직인다는 뜻이 아니다.

### iDP3가 바꾼 요소

| 항목 | DP3 | iDP3 |
|---|---|---|
| 좌표계 | world frame, 고정 작업 영역 crop | camera frame, crop과 분할 없음 |
| 점 수 | 512개 또는 1024개 | 4096개 |
| 점 샘플링 | FPS | voxel sampling 후 uniform sampling |
| encoder | 점별 MLP | pyramid convolutional encoder |
| 예측 대상 | action 4 step | 목표 관절 위치 16 step |
| 학습 diffusion step | 100 | 50 |
| 추론 | DDIM 10회 | DDIM 10회 |

iDP3는 end-effector 자세를 계산할 때 실제 환경의 노이즈가 끼므로 관절 위치를 직접 예측하는 편이 더 정확했다고 설명한다. policy는 로봇 내부 컴퓨터만으로 15Hz로 추론한다. 논문은 voxel과 uniform sampling의 조합이 FPS보다 공간을 고르게 덮고 빠르다고만 적었고 속도 수치는 없다. 카메라 내부 파라미터가 depth 복원에 필요하다는 점은 논문이 아닌 발표자의 추론이다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

### DP3

| 실험 | 조건 | 결과 |
|---|---|---|
| MetaWorld Reach | 시연 5개, 1000회 시험 | 성공 횟수 BC-RNN 0회, IBC 285회, Diffusion Policy 327회, DP3 415회 |
| 시뮬레이션 전체 | 7개 도메인 72개 작업, seed 3개 | 평균 DP3 74.4%, Diffusion Policy 59.8%. 10개 도메인 묶음 중 9개에서 DP3가 높음 |
| MetaWorld 난이도별 | Easy, Medium, Hard, Very Hard | 90.9% 대 83.6%, 61.6% 대 31.1%, 31.7% 대 9.0%, 49.0% 대 26.6% |
| 예외 | DexDeform | DP3 87.8%, Diffusion Policy 90.5% |
| 실제 로봇 | 4개 작업, 시연 40개, 작업당 10회 | DP3 85%, 이미지 DP 35%, depth DP 20% |
| 입력 표현 | 6개 작업, 시연 10개 | point cloud 78.3%, oracle state 76.8%, 이미지 40.7%, RGB-D 34.7%, voxel 32.3%, depth 32.0% |
| 설계 ablation | 같은 6개 작업 | crop 제거 시 78.3%에서 45.3%, DPM-solver++로 교체 시 48.3% |

실제 로봇 작업별 성공률은 Roll-Up, Dumpling, Drill, Pour 순으로 DP3가 90%, 70%, 80%, 100%였다. 이미지 DP는 Drill 70%, Roll-Up 0%였고 depth DP는 Roll-Up 40%, Drill 10%였다. 일반화 시험은 조건마다 1회만 수행했고, DP3는 새 위치 5곳 중 4곳, 새 색 5개, 새 물체 5개, 새 viewpoint 3개에서 성공했다. viewpoint 시험에서는 카메라를 옮길 때마다 사람이 point cloud 변환과 crop 영역을 다시 맞췄다.

발표자는 같은 3D encoder를 BC-RNN과 IBC에 적용했을 때 평균이 각각 9.8%에서 14.5%, 5.0%에서 10.4%로, Diffusion Policy에서는 44.0%에서 74.4%로 올랐다고 소개한다. 자동 자막에서 이 비교의 작업 수는 확인되지 않는다.

### iDP3

| 실험 | 조건 | 결과 (성공/시도) |
|---|---|---|
| 학습 장면 | Pick&Place, 1인칭/3인칭 × 시연 1개/2개 네 조건 합계 | DP 24/106, DP3 0/0, DP(R3M 고정) 62/138, DP(R3M fine-tuning) 99/147, iDP3(DP3 encoder) 58/127, iDP3 75/139 |
| 입력 점 수 | 같은 네 조건 | 1024점 56/129, 2048점 65/128, 4096점 75/139, 8192점 72/132 |
| 시각 encoder | 같은 네 조건 | Linear 58/127, Conv 49/131, Linear+Pyramid 66/134, Conv+Pyramid 75/139 |
| prediction horizon | 같은 네 조건 | 4 step 0/0, 8 step 33/88, 16 step 75/139, 32 step 55/130 |
| 일반화 | 작업당 시연 10개 × 실행 10회, 총 300 episode | 학습 장면은 두 policy가 비슷함. 새 물체, 새 시점, 새 장면에서 iDP3 9/10, 이미지 DP 0/10~3/10 |

시연 1개는 성공 실행 20회를 담은 수집 단위다. 각 조건은 1000 action step 길이의 episode 3회로 평가했고, 정해진 시간 안의 시도 횟수가 방법마다 달라 분모가 다르다. 0/0은 잡기 시도가 없었다는 뜻이다. 일반화 표의 이미지 DP는 R3M을 fine-tuning한 policy이며, Wipe의 일반화는 평가하지 않았다. 일반화 세부는 새 물체에서 Pick&Place 3/10, Pour 1/10, 새 시점에서 2/10, 0/10, 새 장면에서 2/10, 1/10이 이미지 DP의 기록이다.

## 5. 한계와 향후 과제 (Limitations and Future Work)

- DP3의 실제 로봇 비교는 입력과 encoder가 함께 바뀌어 하나의 요소가 낸 효과로 분리할 수 없다.
- DP3의 좋은 결과에는 crop 전처리가 크게 기여했다. 새 환경에서는 crop의 가정을 다시 점검해야 한다.
- DP3의 viewpoint 일반화는 수동 재보정 후의 결과이며, 저자들도 큰 viewpoint 변화는 어렵다고 밝혔다.
- iDP3의 학습 장면 성능은 R3M을 fine-tuning한 2D policy보다 낮았다. 저자는 2D pre-training의 이점을 원인으로 추정했으나 표만으로 원인을 분리하지 않았다.
- iDP3의 camera frame은 시점 불변 표현이 아니며 camera frame만 분리한 ablation도 없다. 시점 일반화는 점 수, encoder, 학습 설정이 결합된 전체 policy의 결과다.
- 정량적인 새 장면 비교는 주방 한 곳뿐이고 그 조건에서는 물체도 함께 바뀐다.
- 발표자는 같은 humanoid 조건에서 pre-training한 2D policy와 3D policy의 시연 수별 성능과 일반화를 함께 비교하고, 센서, 수집, 보정 비용까지 측정할 필요가 있다고 본다.

## 6. 관련 연구 (Related Work)

- [[physical-ai/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching|DSBA 세미나 C03-S01]]은 이 강의가 전제로 삼는 Diffusion Policy와 flow matching을 다룬다.
- [[physical-ai/dsba-2026-physical-ai-seminar-c03-s02-dit-fast|DSBA 세미나 C03-S02]]는 같은 장에서 action을 예측하는 네트워크 구조와 토큰화를 다룬다.
- [[physical-ai/dsba-2026-physical-ai-seminar-ch1-quick-tour|DSBA 세미나 1편]]은 observation, action, 제어 루프의 기본 어휘를 소개한다.
- [[physical-ai/zhao-2023-learning-fine-grained-bimanual-manipulation|ACT와 ALOHA]]는 여러 시점의 action을 함께 예측하는 다른 imitation learning 방법이다.
- [[physical-ai/nvidia-2025-gr00t-n1-an-open-foundation|GR00T N1]]은 humanoid에서 DiT로 action을 생성하는 foundation model이다.

## 7. 용어집 (Glossary)

| 용어 | 강의에서의 의미 |
|---|---|
| DP3 | 단일 시점 point cloud를 64차원 특징으로 압축해 Diffusion Policy의 조건으로 쓰는 policy |
| iDP3 | DP3를 humanoid의 머리 카메라 환경으로 확장한 Improved 3D Diffusion Policy |
| sample prediction | 더해진 노이즈 대신 노이즈 없는 원래 action을 직접 예측하는 학습 방식 |
| FPS | farthest point sampling. 서로 멀리 떨어진 점을 차례로 골라 점 수를 줄이는 방법 |
| camera frame point cloud | world 좌표로 옮기지 않고 카메라를 원점으로 둔 좌표의 point cloud |
| pyramid convolutional encoder | convolution을 쓰고 여러 층의 특징을 함께 쓰는 iDP3의 시각 encoder |
| prediction horizon | policy가 한 번에 예측하는 미래 action의 길이 |

## 8. 그림 후보 (Figure Candidates)

| id | 영상 시각 | 캡션 | 추출 방식 | 수록 |
|---|---|---|---|---|
| slide03 | 01:22 | 두 논문의 입력 표현 변화와 고정 카메라 및 머리 카메라 실험 장면 | keyframe | 원본 보관 |
| slide04 | 01:59 | 단일 시점 point cloud를 64차원 특징으로 압축해 조건으로 쓰는 DP3 개요 | keyframe | 원본 보관 |
| slide05 | 02:41 | iDP3의 요약 수치와 humanoid 시스템 구성 | keyframe | 원본 보관 |
| slide07 | 03:33 | observation을 조건으로 노이즈에서 action sequence를 반복 정제하는 Diffusion Policy 흐름 | keyframe | 위키 본문 |
| slide08 | 04:34 | 시연 수에 따른 2D 이미지 기반 policy의 성공률 곡선과 한계 | keyframe | 원본 보관 |
| slide09 | 05:23 | RGB-D, point cloud, voxel의 차이와 색 유무에 따른 point cloud 예시 | keyframe | 위키 본문 |
| slide10 | 06:14 | depth에서 point cloud와 3D encoder를 거쳐 Diffusion Policy로 이어지는 DP3의 가설 | keyframe | 원본 보관 |
| slide13 | 08:01 | MetaWorld Reach에서 시연 5개로 학습한 네 방법의 목표 도달 성공 위치 | keyframe | 위키 본문 |
| slide14 | 08:55 | crop, FPS, 점별 MLP, max pooling으로 64차원 특징을 만드는 DP3 Perception | keyframe | 위키 본문 |
| slide15 | 10:18 | 원래 action을 복원하는 학습과 DDIM 10회 추론, 4 step 예측 후 3 step 실행 | keyframe | 위키 본문 |
| slide16 | 11:33 | 시뮬레이션 72개 작업과 실제 로봇 4개 작업의 실험 설정 | keyframe | 원본 보관 |
| slide17 | 12:39 | 10개 도메인 묶음별 DP3와 이미지 Diffusion Policy의 성공률 | keyframe | 위키 본문 |
| slide18 | 13:49 | 10개 작업에서 시연 1개부터 50개까지 늘렸을 때의 성공률 곡선 | keyframe | 위키 본문 |
| slide19 | 14:43 | Franka 팔과 Allegro hand로 수행한 실제 로봇 작업 4종의 진행 과정 | keyframe | 원본 보관 |
| slide20 | 15:15 | 실제 로봇 4개 작업에서 DP3, 이미지 DP, depth DP의 성공률 | keyframe | 위키 본문 |
| slide21 | 16:07 | 새 위치 5곳과 새 색 5개에 대한 일반화 시험 결과 | keyframe | 원본 보관 |
| slide22 | 16:45 | 새 물체 5개와 새 viewpoint 3개에 대한 일반화 시험 결과 | keyframe | 위키 본문 |
| slide23 | 17:30 | 여섯 작업에서 입력 표현 6종을 비교한 성공률 표 | keyframe | 위키 본문 |
| slide24 | 18:33 | crop, LayerNorm, sample prediction 등 설계 요소를 하나씩 뺀 ablation 결과 | keyframe | 위키 본문 |
| slide26 | 19:31 | 단일 장면에서 학습해 다양한 장면에 배치하는 iDP3 시스템 구성 | keyframe | 위키 본문 |
| slide27 | 20:05 | teleoperation 범위, 일반화 항목, 실제 평가 episode 수를 비교한 관련 연구 표 | keyframe | 원본 보관 |
| slide28 | 20:43 | 고정 tabletop과 humanoid에서 달라지는 카메라 및 데이터 조건 | keyframe | 위키 본문 |
| slide29 | 21:51 | 한 장면 수집과 학습 후 처음 보는 장면에 배치하는 연구 목표 | keyframe | 원본 보관 |
| slide30 | 22:31 | 세 가지 문제와 대응 설계를 짝지은 iDP3 방법 개요 | keyframe | 원본 보관 |
| slide31 | 23:23 | camera frame 좌표와 voxel sampling, uniform sampling으로 4096점을 만드는 과정 | keyframe | 위키 본문 |
| slide32 | 24:49 | pyramid convolutional encoder와 16 step 목표 관절 위치 예측 구조 | keyframe | 위키 본문 |
| slide33 | 26:03 | humanoid의 Pick&Place, Pour, Wipe 작업과 소량 시연 실험 설정 | keyframe | 원본 보관 |
| slide34 | 27:12 | 학습 장면 네 조건에서 baseline별 성공 횟수와 시도 횟수 | keyframe | 위키 본문 |
| slide35 | 28:16 | 입력 점 수 1024개부터 8192개까지의 성공 횟수 비교 | keyframe | 원본 보관 |
| slide36 | 29:02 | 시각 encoder 구성 네 가지에 따른 성공 횟수 비교 | keyframe | 원본 보관 |
| slide37 | 29:48 | prediction horizon 4 step부터 32 step까지의 성공 횟수 비교 | keyframe | 위키 본문 |
| slide38 | 30:42 | 학습 장면과 새 물체, 새 시점, 새 장면에서 iDP3와 이미지 DP 비교 | keyframe | 위키 본문 |
| slide39 | 31:43 | 카메라가 크게 움직여도 물체를 잡는 iDP3와 실패하는 이미지 DP | keyframe | 위키 본문 |
| slide40 | 32:30 | 물체 일반화 시험에 쓴 학습하지 않은 컵과 병 | keyframe | 원본 보관 |
| slide41 | 33:07 | 여러 장면에서의 iDP3 실행 예와 이미지 DP의 떨림 및 놓침 사례 | keyframe | 위키 본문 |
| slide43 | 33:56 | 두 논문의 결론과 발표자 의견 | keyframe | 원본 보관 |
