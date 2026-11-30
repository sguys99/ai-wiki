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
source: dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3.md
figures:
  - id: slide07
    label: Slide 7
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide07.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide07.png
    timestamp: "03:33"
    strategy: keyframe
    caption: "observation을 조건으로 노이즈에서 action sequence를 반복 정제하는 Diffusion Policy 흐름"
    curated: true
  - id: slide09
    label: Slide 9
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide09.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide09.png
    timestamp: "05:23"
    strategy: keyframe
    caption: "RGB-D, point cloud, voxel의 차이와 색 유무에 따른 point cloud 예시"
    curated: true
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
  - id: slide20
    label: Slide 20
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide20.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide20.png
    timestamp: "15:15"
    strategy: keyframe
    caption: "실제 로봇 4개 작업에서 DP3, 이미지 DP, depth DP의 성공률"
    curated: true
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
  - id: slide28
    label: Slide 28
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide28.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide28.png
    timestamp: "20:43"
    strategy: keyframe
    caption: "고정 tabletop과 humanoid에서 달라지는 카메라 및 데이터 조건"
    curated: true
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
  - id: slide34
    label: Slide 34
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide34.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide34.png
    timestamp: "27:12"
    strategy: keyframe
    caption: "학습 장면 네 조건에서 baseline별 성공 횟수와 시도 횟수"
    curated: true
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
  - id: slide41
    label: Slide 41
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide41.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3-figures/slide41.png
    timestamp: "33:07"
    strategy: keyframe
    caption: "여러 장면에서의 iDP3 실행 예와 이미지 DP의 떨림 및 놓침 사례"
    curated: true
---

## 요약

DP3(3D Diffusion Policy)와 iDP3(Improved 3D Diffusion Policy)는 action을 만드는 방법은 그대로 두고 policy에 주는 시각 입력만 바꾼 연구다. policy는 현재 observation을 받아 다음 action을 정하는 함수를 말한다. 두 연구 모두 Diffusion Policy의 생성 구조를 유지하면서 카메라 이미지 대신 3차원 점의 집합을 조건으로 사용한다.

DP3는 고정 카메라 한 대가 보는 작업대에서 적은 시연 데이터(demonstration)로 얼마나 잘 배우는지를 검증한다. 시뮬레이션 72개 작업의 평균 성공률은 74.4%로 이미지 기반 Diffusion Policy의 59.8%보다 14.6%p 높았고, 실제 로봇 4개 작업에서는 85%와 35%로 차이가 더 컸다. iDP3는 같은 방법을 머리 카메라가 달린 humanoid로 옮긴다. 한 실험실에서 수집한 데이터로 학습한 policy가 처음 보는 물체, 시점, 주방에서 각 10회 중 9회 성공했다.

두 결과는 서로 다른 주장을 뒷받침한다. **DP3의 근거는 적은 시연에서의 성능이고, iDP3의 근거는 새 조건으로 옮길 때의 일반화다.** iDP3의 학습 장면 성능은 오히려 R3M을 fine-tuning한 2D 이미지 policy보다 낮았으므로, 발표자는 두 결과를 하나의 주장으로 묶지 않는다.

## 시리즈와 커리큘럼에서의 위치

이 글은 서울대학교 산업공학과 DSBA 연구실 임훈 박사과정의 35분 7초 발표를 정리한 것이다. 커리큘럼 3장 "Action 생성 도구"는 [[physical-ai/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching|Diffusion Policy와 flow matching]], [[physical-ai/dsba-2026-physical-ai-seminar-c03-s02-dit-fast|DiT와 FAST]], 그리고 이 발표의 DP3와 iDP3로 구성된다. 앞선 회차가 action을 어떻게 생성하고 표현하는지를 다뤘다면, 이 회차는 같은 계열의 policy에 어떤 시각 입력을 제공할지를 다룬다.

| 다루는 논문 | 발표 학회 | 실험 환경 | 이 강의에서 확인하는 질문 |
|---|---|---|---|
| 3D Diffusion Policy (DP3) | RSS 2024 | 고정 카메라 1대, tabletop, 시뮬레이션과 Franka 팔 | 입력을 3D로 바꾸면 적은 시연에서 성능이 올라가는가 |
| Generalizable Humanoid Manipulation with 3D Diffusion Policies (iDP3) | IROS 2025 | 머리 카메라가 달린 humanoid, 로봇 내부 컴퓨터 | 한 장면에서 학습한 조작을 다른 생활 공간에서도 수행하는가 |

두 논문은 모두 시연을 보고 로봇의 움직임을 배우는 visual imitation learning 연구다. imitation learning은 사람이 시연한 observation과 action의 쌍을 보고 같은 상황에서 같은 action을 내도록 학습하는 방법이다.

## 배경

### Diffusion Policy가 action을 만드는 방식

Diffusion Policy가 생성하는 대상은 이미지가 아니라 앞으로 실행할 action의 묶음, 즉 action sequence다. 최근 카메라 이미지와 로봇 상태는 그 action을 만들기 위한 조건일 뿐이다. 학습할 때는 시연 데이터에서 잘 수행된 action 구간을 가져와 노이즈를 섞고, 모델은 현재 observation을 참고해 그 노이즈를 제거하는 방향을 배운다.

실행할 때는 정답 action이 없으므로 무작위 노이즈에서 시작한다. observation을 조건으로 denoising을 여러 번 반복하면 실행 가능한 action sequence가 만들어진다. denoising은 노이즈가 섞인 값에서 노이즈를 조금씩 걷어내 원래 데이터에 가까운 값을 복원하는 과정이다.

생성한 action sequence는 끝까지 실행하지 않는다. 앞부분만 실행한 다음 카메라를 다시 보고 새 sequence를 예측한다. 발표자는 이 방식을 receding horizon 제어라고 부른다. 한 번에 여러 step을 예측하므로 움직임이 연속적이고, 자주 다시 예측하므로 물체 위치나 주변 상황이 바뀌어도 대응할 수 있다.

![[assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide07.png]]
*슬라이드 7. observation을 조건으로 노이즈에서 action sequence를 반복 정제하는 Diffusion Policy 흐름. [영상 03:33](https://www.youtube.com/watch?v=LIMwuvrUOf0&t=213s)*

### 2D 이미지 입력의 한계

시각 입력이 RGB 이미지라면 policy는 물체를 알아보는 일과 action에 필요한 공간 관계를 함께 학습해야 한다. 예를 들어 화면의 같은 위치에 있는 컵이라도 카메라 각도와 거리에 따라 실제로 손을 얼마나 움직여야 하는지가 다르다. 색, 배경 질감, 시점도 위치와 형상 정보에 함께 섞여 있다.

따라서 같은 조작을 다양한 외형에서 수행하려면 시연이나 data augmentation으로 그 변화를 학습시켜야 한다. 기존 Diffusion Policy의 실제 로봇 작업은 시연 100개에서 200개를 사용했다. 발표자는 이 숫자를 모두 2D 입력 탓으로 돌릴 수는 없다고 덧붙인다. DP3가 제기하는 질문은 action 모델뿐 아니라 입력 표현도 바꾸면 적은 시연에서 공간 관계를 더 쉽게 학습할 수 있는지다.

### 3D 입력 표현의 종류

같은 depth 정보에서 출발해도 policy에 전달하는 자료 구조는 여러 가지다. 표현에 따라 맞는 encoder와 연산량이 달라진다.

| 표현 | 자료 구조 | 특징 |
|---|---|---|
| RGB-D | 이미지 격자의 각 픽셀에 거리를 함께 저장한다 | 이미지 encoder를 그대로 쓸 수 있으나 3D 구조는 encoder가 학습해야 한다 |
| point cloud | depth를 카메라 모델로 역투영해 센서가 본 표면을 (x, y, z) 점의 집합으로 나타낸다 | 점의 순서가 없으므로 순서와 무관한 encoder가 필요하다 |
| voxel | 3차원 공간 자체를 격자로 나누고 칸마다 값을 둔다 | 해상도를 높이면 빈 칸이 많아지고 연산량이 커진다 |

point cloud는 depth 센서가 본 표면을 3차원 좌표의 점들로 나타낸 데이터를 말한다. 아래 슬라이드의 오른쪽 두 그림은 색을 붙인 point cloud와 색을 뺀 point cloud다. DP3는 색 없이 좌표만 사용한다. depth 센서를 갖추는 것과 그 정보를 policy에 어떤 형태로 전달하는지는 별개의 선택이며, 뒤의 표현 비교 실험에서 이 차이가 크게 나타난다.

![[assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide09.png]]
*슬라이드 9. RGB-D, point cloud, voxel의 차이와 색 유무에 따른 point cloud 예시. [영상 05:23](https://www.youtube.com/watch?v=LIMwuvrUOf0&t=323s)*

### DP3의 가설

DP3의 가설은 depth를 3D 좌표로 바꿔 센서가 본 표면의 위치와 형상을 policy에 직접 전달하면, policy가 픽셀에서 거리와 형상을 처음부터 추론하는 부담이 줄어든다는 것이다. 흐름은 depth, point cloud, 3D encoder, Diffusion Policy 순서다. 색을 뺀 것도 외형보다 기하 정보에 집중하려는 선택이다.

기본 action 생성 구조를 유지한다는 말이 가중치를 고정한다는 뜻은 아니다. 새 encoder와 policy는 시연 데이터로 함께 학습한다.

## DP3의 구조

### 전체 구성

DP3는 Perception과 Decision 두 부분으로 나뉜다. Perception은 point cloud를 64차원 특징 하나로 만들고, Decision은 그 특징과 로봇 상태를 조건으로 미래 action을 생성한다. 대규모 3D pre-training 모델 없이 작은 MLP encoder만으로 높은 성능을 냈다는 점이 특징이다.

발표자는 3D 입력의 이득이 생성 방식에 따라 다르다는 수치도 소개한다. 같은 3D encoder를 적용했을 때 BC-RNN은 평균 9.8%에서 14.5%로, IBC는 5.0%에서 10.4%로, Diffusion Policy는 44.0%에서 74.4%로 올랐다. 성공률 상승 폭은 Diffusion Policy가 가장 크다. 다만 자동 자막에서 이 비교에 쓰인 작업 수는 확인되지 않는다.

### 3D 공간 관계가 필요한 이유

MetaWorld Reach는 그리퍼를 지정된 목표 점까지 보내는 단순한 작업이다. 아래 그림의 각 점은 목표 위치의 3D 좌표다. 빨간 점은 학습에 쓴 시연 5개의 목표이고, 학습 뒤 목표를 공간 곳곳으로 바꿔 1000번 시험했을 때 성공한 목표 위치를 파란 점으로 표시했다.

| 방법 | 성공 횟수 (1000회 중) | 성공 위치의 분포 |
|---|---:|---|
| BC-RNN | 0회 | 성공 없음 |
| IBC | 285회 | 학습 목표 근처의 납작한 영역에 몰림 |
| Diffusion Policy | 327회 | 학습 목표 근처의 납작한 영역에 몰림 |
| DP3 | 415회 | 3D 공간 전체에 퍼짐 |

목표의 3D 위치가 입력에 직접 들어 있으면 적은 시연으로도 새 위치에 대응할 수 있다는 것이 DP3의 해석이다. 발표자는 이 원인 해석이 저자의 설명이며 논문이 따로 증명하지는 않았다고 짚는다. 또 Reach 한 작업의 예시이므로 전체 효과는 뒤의 결과와 함께 봐야 한다.

![[assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide13.png]]
*슬라이드 13. MetaWorld Reach에서 시연 5개로 학습한 네 방법의 목표 도달 성공 위치. [영상 08:01](https://www.youtube.com/watch?v=LIMwuvrUOf0&t=481s)*

### Perception

Perception의 핵심은 depth를 3D 점으로 바꾸고 작은 MLP로 64차원 특징 하나에 압축해 policy의 조건으로 쓰는 것이다. 처리는 여섯 단계로 이뤄진다.

| 단계 | 처리 | 목적 |
|---|---|---|
| 1. 좌표 변환 | 카메라 내부, 외부 파라미터로 depth의 점을 world 좌표계로 옮긴다 | 로봇 작업 공간 기준으로 점을 다룬다 |
| 2. crop | 작업 공간에 고정한 상자 밖의 점을 지운다 | 배경을 줄이고 필요한 부분만 남긴다 |
| 3. FPS | 서로 멀리 떨어진 점을 차례로 골라 512개 또는 1024개로 줄인다 | 공간을 고르게 덮으면서 입력 크기와 연산량을 제한한다 |
| 4. 점별 MLP | 각 점의 XYZ에 같은 MLP를 적용한다. 차원은 3, 64, 128, 256으로 늘고 LayerNorm과 ReLU를 쓴다 | 점마다 기하 특징을 만든다 |
| 5. max pooling | 점별 특징을 하나로 합친다 | 점이 들어온 순서가 바뀌어도 같은 전체 특징을 얻는다 |
| 6. projection | 64차원으로 줄여 policy에 전달한다 | 조건의 크기를 작게 유지한다 |

crop은 센서가 처음부터 물체만 보는 것이 아니라 좌표 변환과 작업 영역 설정으로 필요한 부분만 남기는 단계다. encoder는 작은 네트워크지만 action 학습의 손실로 policy와 함께 최적화된다. 발표자는 world 좌표와 고정 crop이 필요했다는 점이 뒤에서 humanoid로 옮길 때의 문제와 연결된다고 강조한다.

![[assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide14.png]]
*슬라이드 14. crop, FPS, 점별 MLP, max pooling으로 64차원 특징을 만드는 DP3 Perception. [영상 08:55](https://www.youtube.com/watch?v=LIMwuvrUOf0&t=535s)*

### Decision

Decision은 3D 특징과 로봇 상태를 조건으로 action sequence를 만들고 그중 앞부분만 실행한다. 학습할 때는 시연의 action sequence에 노이즈를 섞고 조건을 보고 원래 action을 복원하도록 한다. 원래 action과 예측의 차이로 encoder와 policy를 함께 학습하며, 학습 diffusion timestep은 100개다.

DP3는 더해진 노이즈를 맞히는 대신 노이즈가 없는 원래 action을 직접 예측한다. 이 방식을 sample prediction이라 하며, 논문은 고차원 action 생성에 더 낫고 수렴도 빨라진다고 설명한다. 배경에서 본 Diffusion Policy의 일반적인 설명은 노이즈를 예측하는 방식이므로 두 학습 목표를 구분해야 한다.

실행할 때는 Gaussian 노이즈에서 시작해 같은 조건으로 DDIM denoising을 10회 반복한다. 이때 세 종류의 숫자가 등장한다.

| 숫자 | 의미 |
|---|---|
| observation 2 step | 최근 2 step의 observation을 조건으로 쓴다 |
| 예측 4 step, 실행 3 step | 4 step 길이의 action sequence를 만들고 3 step만 실행한 뒤 새 observation으로 다시 예측한다 |
| denoising 10회 | action sequence 하나를 계산하는 반복 횟수다. 로봇이 10번 움직인다는 뜻이 아니다 |

입력은 3D로 바뀌었지만 observation을 보고 action sequence를 만들어 일부만 실행하는 기본 구조는 그대로다.

![[assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide15.png]]
*슬라이드 15. 원래 action을 복원하는 학습과 DDIM 10회 추론, 4 step 예측 후 3 step 실행. [영상 10:18](https://www.youtube.com/watch?v=LIMwuvrUOf0&t=618s)*

## DP3의 실험

### 평가 설정

결과를 읽기 전에 평가 단위를 구분해야 한다. 시뮬레이션과 실제 로봇은 시연 수, 평가 횟수, 집계 방식이 모두 다르다.

| 구분 | 시뮬레이션 | 실제 로봇 |
|---|---|---|
| 규모 | 7개 도메인, 72개 작업 | 4개 작업 |
| 시연 수 | 작업당 10개, DexArt와 HORA는 100개 | 작업당 40개 |
| 데이터 출처 | MetaWorld는 script, DexDeform은 사람의 teleoperation, 나머지는 강화학습 expert의 성공 trajectory | 사람이 팔과 그리퍼는 키보드로, hand는 손 동작을 시각 기반 retargeting으로 teleoperation |
| 하드웨어 | 시뮬레이터 | Franka 팔에 Allegro hand 또는 그리퍼, L515 카메라 1대 |
| 평가 | seed 3개, 200 epoch마다 20 episode 평가, seed별 상위 5회 성공률의 평균 | 방법별 작업당 10회 |

시뮬레이션 수치는 학습 중 주기적으로 평가한 결과 중 상위 5회를 평균한 값이다. 따라서 마지막 checkpoint 하나만 평가하는 방식과 집계 기준이 다르다. 표현과 설계 ablation은 Adroit 3개 작업과 MetaWorld 3개 작업, 시연 10개로 따로 평가했다. 일반화 실험은 새 위치, 색, 물체, 시점 조건마다 1회씩만 시험했다.

### 시뮬레이션 결과

10개 도메인 묶음 중 9개에서 DP3의 성공률이 이미지 Diffusion Policy보다 높았다. 72개 작업 평균은 74.4%와 59.8%다.

| 도메인 묶음 (작업 수) | DP3 | Diffusion Policy |
|---|---:|---:|
| Adroit (3) | 68.3% | 31.7% |
| Bi-DexHands (6) | 70.2% | 61.3% |
| DexArt (4) | 68.5% | 49.0% |
| DexDeform (6) | 87.8% | 90.5% |
| DexMV (2) | 99.5% | 95.0% |
| HORA (1) | 71.0% | 49.0% |
| MetaWorld Easy (28) | 90.9% | 83.6% |
| MetaWorld Medium (11) | 61.6% | 31.1% |
| MetaWorld Hard (6) | 31.7% | 9.0% |
| MetaWorld Very Hard (5) | 49.0% | 26.6% |
| 평균 (72) | 74.4% | 59.8% |

MetaWorld에서는 Easy의 차이가 7.3%p로 작지만 Medium 이상에서는 20%p 넘게 벌어진다. 논문 본문은 성공률 90% 이상인 작업이 DP3는 약 30개, Diffusion Policy는 15개 미만이라고 보고한다. 반면 변형 물체를 다루는 DexDeform에서는 이미지 policy가 2.7%p 높아, 3D 표현이 모든 작업에서 앞서는 것은 아니다. 발표자는 MetaWorld 난이도 구분이 다른 연구의 분류를 따른 것이며 구분 기준은 DP3 논문에 없다고 밝힌다.

![[assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide17.png]]
*슬라이드 17. 10개 도메인 묶음별 DP3와 이미지 Diffusion Policy의 성공률. [영상 12:39](https://www.youtube.com/watch?v=LIMwuvrUOf0&t=759s)*

### 시연 수에 따른 성능

같은 시연 수에서의 비교만으로는 데이터 효율을 알 수 없다. 아래 곡선은 10개 작업에서 시연 수를 1개부터 50개까지 바꿔 본 결과다. 빨간색이 DP3, 파란색이 이미지 Diffusion Policy이며, 가로는 시연 수, 세로는 성공률이다. 같은 성공률에 도달하는 데 어느 쪽이 시연을 더 적게 쓰는지 읽을 수 있다.

- Adroit에서는 두 방법 모두 시연이 늘면 좋아지지만, DP3가 더 적은 시연에서 같은 정확도에 먼저 도달한다.
- MetaWorld 일부 작업에서는 시연을 늘려도 이미지 policy가 따라오지 못한다. 그림에서는 Assembly가 가장 뚜렷하다.
- 논문은 Assembly와 Disassemble에서 시연이 충분할 때 DP3가 더 높다고 설명하지만, Disassemble의 차이는 크지 않다.
- Shelf Place처럼 두 방법이 거의 같은 작업도 있어 개선 폭은 작업마다 다르다.

![[assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide18.png]]
*슬라이드 18. 10개 작업에서 시연 1개부터 50개까지 늘렸을 때의 성공률 곡선. [영상 13:49](https://www.youtube.com/watch?v=LIMwuvrUOf0&t=829s)*

### 실제 로봇 결과

실제 로봇 실험은 네 가지 작업을 사용한다. Roll-Up은 반죽을 마는 작업, Dumpling은 반죽을 감싼 뒤 주름을 잡는 작업, Drill은 드릴을 잡아 큐브에 대는 작업, Pour는 그릇을 잡아 붓고 내려놓는 작업이다. 앞의 두 작업은 모양이 변하는 물체와 손가락 조작을 포함하므로 단순한 강체 집기만 평가한 것이 아니다. 입력은 depth 카메라 한 대로 보이는 표면뿐이다.

| 방법 | Roll-Up | Dumpling | Drill | Pour | 평균 |
|---|---:|---:|---:|---:|---:|
| Diffusion Policy (이미지) | 0% | 30% | 70% | 40% | 35.0% |
| Diffusion Policy (depth 이미지) | 40% | 20% | 10% | 10% | 20.0% |
| DP3 | 90% | 70% | 80% | 100% | 85.0% |

작업마다 10회씩 평가했으므로 10%p가 성공 1회에 해당한다. baseline의 양상도 서로 다르다. 이미지 DP는 Drill에서 70%였지만 Roll-Up은 한 번도 성공하지 못했고, depth DP는 Roll-Up에서 40%였지만 Drill은 10%였다. 즉 depth 정보를 추가하는 것만으로 성능이 좋아지지 않았으며, 같은 센서 정보라도 point cloud로 표현하고 처리하는 방식이 중요하다. 다만 이 비교에서는 입력과 encoder가 함께 바뀌어, 발표자는 특정 요소 하나의 인과 효과로 해석하지 않는다.

![[assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide20.png]]
*슬라이드 20. 실제 로봇 4개 작업에서 DP3, 이미지 DP, depth DP의 성공률. [영상 15:15](https://www.youtube.com/watch?v=LIMwuvrUOf0&t=915s)*

### 학습에 없던 조건으로의 일반화

학습에 없던 조건에서 DP3는 대부분 성공했다. 각 조건은 1회씩만 시험했으므로 이 결과는 일반화 가능성을 보여주는 사례이며 안정적인 성공률 추정과는 구분해야 한다.

| 조건 | 작업 | 이미지 DP | depth DP | DP3 |
|---|---|---:|---:|---:|
| 새 위치 5곳 | Pour | 0/5 | 0/5 | 4/5 |
| 새 색 5개 | Drill | 0/5 | 0/5 | 5/5 |
| 새 물체 5개 | Drill | 1/5 | 1/5 | 5/5 |
| 새 viewpoint 3개 | Roll-Up | 0/3 | 0/3 | 3/3 |

DP3는 RGB를 입력으로 쓰지 않으므로 물체 색이 바뀌어도 입력 자체가 달라지지 않는다. 그런데 색을 쓰지 않는 depth DP도 실패한다. 즉 외형 변화에 덜 민감한 것과 기본 조작을 잘하는 것은 별개의 문제다.

viewpoint 실험에서는 조건을 특히 주의해 읽어야 한다. 카메라를 옮길 때마다 사람이 point cloud의 좌표 변환과 crop 영역을 다시 맞췄다. 이미지가 달라져도 world 좌표에서는 비슷한 작업 표현이 나오도록 조정한 뒤 얻은 결과이므로, 보정 없이 임의의 시점 변화에 대응한다는 증거는 아니다. 저자들도 큰 viewpoint 변화는 어렵다고 밝혔다.

이런 수동 조정은 고정된 tabletop에서는 가능하지만, 카메라와 몸이 함께 움직이는 humanoid에서는 매번 다시 맞춰야 하는 부담이 된다. 이 지점이 iDP3로 이어진다.

![[assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide22.png]]
*슬라이드 22. 새 물체 5개와 새 viewpoint 3개에 대한 일반화 시험 결과. [영상 16:45](https://www.youtube.com/watch?v=LIMwuvrUOf0&t=1005s)*

### 입력 표현 비교

DP3가 단순한 point cloud를 고른 근거는 시연 10개를 쓰는 6개 작업에서 입력 표현과 그에 맞는 encoder를 바꿔 가며 비교한 표다.

| 입력 표현 | 평균 성공률 |
|---|---:|
| Point cloud | 78.3% |
| Oracle state | 76.8% |
| Image | 40.7% |
| RGB-D | 34.7% |
| Voxel | 32.3% |
| Depth | 32.0% |

oracle state는 물체 상태, 목표, 로봇 속도처럼 작업에 필요한 정보를 직접 알려준 입력이다. point cloud가 이와 비슷한 성공률을 냈다는 것은 센서가 본 기하 정보만으로 이 작업들에 필요한 정보가 충분히 전달됐다는 뜻으로 볼 수 있다. 반면 depth를 쓰는 RGB-D, depth, voxel은 모두 이미지보다 낮았다. 성능을 가른 것은 depth의 유무보다 표현과 encoder의 조합이다.

이 실험은 policy의 가중치를 고정하고 입력만 바꾼 비교가 아니다. 또 6개 작업의 결과이므로 모든 환경에서 point cloud가 최적이라고 일반화할 수는 없다.

![[assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide23.png]]
*슬라이드 23. 여섯 작업에서 입력 표현 6종을 비교한 성공률 표. [영상 17:30](https://www.youtube.com/watch?v=LIMwuvrUOf0&t=1050s)*

### 설계 요소 ablation

ablation은 구성 요소를 하나씩 빼거나 바꿔 그 요소가 성능에 주는 영향을 측정하는 실험이다. DP3의 설계 요소 중 영향이 가장 큰 것은 crop이다.

| 설계 변경 | 평균 성공률 | 발표자가 정리한 해당 요소의 역할 |
|---|---:|---|
| DP3 (전체) | 78.3% | 기준 |
| crop 제거 | 45.3% | 작업 공간 밖의 배경 제거 |
| LayerNorm 제거 | 73.0% | 학습 안정 |
| sample prediction 제거 | 67.0% | 빠른 수렴 |
| projection 제거 | 77.7% | 추론 속도 |
| 색 추가 | 72.0% | 색 제외는 외형 일반화에 도움 |
| DDIM을 DPM-solver++로 교체 | 48.3% | 저차원 작업에서는 비슷하나 고차원 hand 작업에서 실패 |

crop을 빼면 평균이 33.0%p 하락한다. DP3의 좋은 결과가 point cloud 자체만이 아니라 관련 없는 배경을 줄이는 전처리에도 기대고 있다는 뜻이다. 나머지 요소는 평균 정확도보다 다른 이점을 위해 선택됐다. 이 표가 calibration 비용을 직접 측정한 것은 아니지만, crop에 대한 의존은 설계를 새 환경으로 옮길 때 그 전처리 가정을 다시 점검해야 한다는 점을 보여준다.

![[assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide24.png]]
*슬라이드 24. crop, LayerNorm, sample prediction 등 설계 요소를 하나씩 뺀 ablation 결과. [영상 18:33](https://www.youtube.com/watch?v=LIMwuvrUOf0&t=1113s)*

## DP3에서 iDP3로

### 연구 배경

iDP3의 출발점은 실험실에서 배운 조작을 다른 생활 공간에서도 수행하는 것이다. humanoid 하드웨어와 teleoperation 기술은 많이 발전했지만, 시연을 잘 따라 하는 것과 수집 장소 밖에서 자율적으로 조작하는 것은 다른 문제다. 그래서 iDP3는 같은 장소의 성공률만이 아니라 배경, 물체, 카메라 observation이 바뀌었을 때도 조작이 유지되는지를 평가한다.

아래 그림은 iDP3의 전체 시스템이다. 왼쪽부터 LiDAR 카메라와 dexterous hand를 단 humanoid 플랫폼, 사람이 수집하는 시연 데이터, egocentric 3D 표현으로 학습하는 Improved 3D Diffusion Policy, 단일 장면 학습 후 다양한 장면에 배치하는 단계가 이어진다.

![[assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide26.png]]
*슬라이드 26. 단일 장면에서 학습해 다양한 장면에 배치하는 iDP3 시스템 구성. [영상 19:31](https://www.youtube.com/watch?v=LIMwuvrUOf0&t=1171s)*

관련 연구 표는 teleoperation 능력과 학습된 policy의 일반화를 구분해 읽어야 한다. HumanPlus나 OmniH2O처럼 사람이 전신을 조종할 수 있다고 해서 학습한 조작 policy가 새 장면으로 바로 전이되는 것은 아니다. 여러 장소에서 데이터를 모으면 장면 변화에 대응할 수 있지만 장소마다 시연을 수집하는 비용이 커진다. DP3는 물체와 시점 변화, ManiWhere는 tabletop의 장면 전이를 보였고, humanoid의 장면 전이는 남은 과제였다. iDP3는 이 표에서 실제 평가 episode 2253회를 보고한다.

### humanoid에서 달라지는 두 조건

DP3를 humanoid에 적용하면 카메라와 데이터 두 조건이 달라진다.

| 조건 | 고정 tabletop (DP3) | humanoid |
|---|---|---|
| 카메라 | 카메라와 작업 공간의 관계를 한 번 맞추면 계속 유지된다 | 머리와 허리가 움직이면서 카메라 observation도 달라진다. 새 장소마다 world 좌표 정렬과 수동 crop을 반복해야 한다 |
| 데이터 | 시뮬레이션 script나 키보드 teleoperation | 사람이 준 시연에는 손떨림이 있고 depth 센서가 만든 point cloud에도 노이즈가 있다 |

iDP3 논문은 world frame에서는 대상 물체를 쉽게 분리할 수 있다고 설명한다. 발표자는 DP3의 고정 작업 영역 crop을 논문이 말하는 segmentation 단계로 보고 같은 뜻으로 쓴다고 밝힌다. world 좌표를 쓰는 것이 원리적으로 불가능하지는 않으며, 문제는 그 좌표를 안정적으로 유지하고 작업 영역을 다시 정하는 비용이다.

![[assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide28.png]]
*슬라이드 28. 고정 tabletop과 humanoid에서 달라지는 카메라 및 데이터 조건. [영상 20:43](https://www.youtube.com/watch?v=LIMwuvrUOf0&t=1243s)*

### 연구 목표와 대응 설계

연구 목표는 한 장소에서만 시연을 수집해 policy를 학습하고, 그 policy를 새로운 장소에 그대로 가져가 실행하는 것이다. 여러 장소의 데이터를 미리 모아 두는 설정이 아니며, 장소마다 외부 보정이나 수동 분할을 다시 하지 않는 것이 실제 사용 측면의 목표다. 즉 데이터 수집 장면을 넓히는 대신 표현과 policy 설계를 바꿔 장면 변화에 대응한다.

| 문제 | 대응 설계 |
|---|---|
| 수집 장면에 제한된 policy 일반화 | DP3의 3D point cloud policy를 출발점으로 삼는다 |
| 카메라 이동과 반복 보정 부담 | camera frame point cloud를 쓰고 world 정렬과 수동 crop을 뺀다 |
| crop 없이 남는 배경 | 입력을 4096점으로 늘리고 pyramid convolutional encoder를 쓴다 |
| 시연 손떨림과 센서 노이즈 | 목표 관절 위치를 직접 예측하고 16 step 구간을 한 번에 생성한다 |

이 선택들은 하나의 시스템으로 묶여 있다. 발표자는 모든 이점을 특정 요소 하나 덕분으로 해석하지 않고, 각 ablation과 전체 일반화 결과를 나눠 읽는다.

## iDP3의 설계

### camera frame point cloud

iDP3는 world 좌표로 옮기지도 작업 공간을 crop하지도 않고 카메라 좌표의 point cloud를 그대로 쓴다. depth를 점으로 복원하면 카메라를 원점으로 하는 (x, y, z) 좌표가 나오고, 카메라가 움직이면 원점과 좌표 방향도 함께 움직인다. 그 결과 책상과 배경까지 입력에 남는다.

이 장면 전체를 담기 위해 점 수를 1024개에서 4096개로 늘린다. 점이 많아져도 물체와 배경이 저절로 분리되지는 않는다. 4096점은 두 단계로 만든다.

1. voxel sampling으로 공간 격자 한 칸마다 점을 줄여 가까이 몰린 점을 정리한다. voxel은 점을 줄이는 전처리이며 policy 입력을 격자로 바꾸는 것은 아니다.
2. uniform sampling으로 남은 점에서 균일하게 골라 최종 4096점을 맞춘다.

논문은 이 조합이 FPS보다 공간을 고르게 덮으면서 추론이 빠르다고만 적었고 속도 수치는 없다. 발표자는 FPS가 점을 하나씩 반복해서 고르므로 점이 많을수록 느려지는 반면 voxel과 uniform sampling은 한 번에 처리할 수 있다고 설명한다. 카메라 내부 파라미터가 depth 복원에 필요하다는 점은 논문에 직접 나오지 않는 발표자의 추론이다. 또 camera frame은 시점 불변 표현이 아니므로 시점 변화에 대응하는지는 평가로 확인해야 한다.

![[assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide31.png]]
*슬라이드 31. camera frame 좌표와 voxel sampling, uniform sampling으로 4096점을 만드는 과정. [영상 23:23](https://www.youtube.com/watch?v=LIMwuvrUOf0&t=1403s)*

### encoder와 policy

전처리한 4096점은 시각 encoder로 들어간다. iDP3는 DP3의 점별 MLP 대신 convolution을 쓰고 여러 층의 특징을 함께 쓰는 pyramid 구성을 적용한다. 이 시각 특징에 현재 로봇의 관절 위치 q를 더해 조건으로 쓴다. 장면 정보와 함께 로봇의 현재 자세가 필요하기 때문이다.

policy가 생성하는 것은 앞으로 16 step의 목표 관절 위치다. 논문은 end-effector 자세를 계산할 때 실제 환경의 노이즈가 끼므로 관절 위치를 직접 쓰는 편이 더 정확했다고 설명한다. end-effector는 로봇 팔 끝에서 물체와 직접 접촉하는 손이나 그리퍼를 말한다. 학습은 시연 action에 노이즈를 더하고 원래 action으로 복원하도록 하며, 추론은 노이즈에서 시작해 DDIM으로 10회 denoising해 16 step의 action을 만든다. 이렇게 만든 policy는 로봇 내부 컴퓨터만으로 15Hz로 추론한다.

![[assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide32.png]]
*슬라이드 32. pyramid convolutional encoder와 16 step 목표 관절 위치 예측 구조. [영상 24:49](https://www.youtube.com/watch?v=LIMwuvrUOf0&t=1489s)*

### DP3와 iDP3의 비교

| 항목 | DP3 | iDP3 |
|---|---|---|
| 좌표계 | world frame | camera frame |
| 배경 처리 | 고정 작업 영역 crop | crop과 분할 없음 |
| 점 수 | 512개 또는 1024개 | 4096개 |
| 점 샘플링 | FPS | voxel sampling 후 uniform sampling |
| 시각 encoder | 점별 MLP와 max pooling | pyramid convolutional encoder |
| 예측 대상 | action 4 step (3 step 실행) | 목표 관절 위치 16 step |
| 학습 diffusion step | 100 | 50 |
| 추론 반복 | DDIM 10회 | DDIM 10회 |

생성 구조는 같고, encoder가 convolution으로, 예측 길이가 4 step에서 16 step으로, 학습 diffusion step이 100에서 50으로 바뀐다. 16은 예측하는 action 구간의 길이이고 10은 그 구간을 만드는 계산 반복 횟수이므로 서로 다른 의미의 숫자다.

## iDP3의 실험

### 실험 설정

학습 성능과 설계 비교에는 컵을 잡아 옆으로 옮기는 Pick&Place를 쓴다. 손과 컵의 크기가 비슷해 작은 오차도 충돌이나 잡기 실패로 이어진다. 표의 네 조건은 1인칭(1st)과 3인칭(3rd) 시점, 시연 1개와 2개를 조합한 것이다.

- 시연 1개는 성공 실행 한 번이 아니라 성공 실행 20회가 들어 있는 수집 단위다.
- 물체 위치는 10×20cm 영역 안에서 무작위로 정한다.
- 각 조건은 1000 action step 길이의 episode 3회로 평가한다.
- 결과의 분자는 성공 횟수, 분모는 시도 횟수다. 정해진 시간 안에 시도한 횟수가 방법마다 달라 분모가 같지 않다.
- 비교 대상은 ResNet18 기반 DP, R3M을 고정하거나 fine-tuning한 DP, 원래 DP3, DP3 encoder를 쓴 iDP3, 최종 iDP3다.
- 모두 AdamW로 300 epoch 학습했다. 이미지 policy는 같은 backbone과 224×224 입력, Random Crop과 Color Jitter를 사용했다.

### 학습 장면 성능

학습 장면에서는 pre-training한 이미지 policy가 강한 baseline이다. 아래 표의 성공 비율은 성공과 시도 횟수로 계산한 값이다.

| 방법 | 성공/시도 (네 조건 합계) | 성공 비율 |
|---|---:|---:|
| DP (ResNet18) | 24/106 | 22.6% |
| DP3 | 0/0 | 시도 없음 |
| DP (R3M 고정) | 62/138 | 44.9% |
| DP (R3M fine-tuning) | 99/147 | 67.3% |
| iDP3 (DP3 encoder) | 58/127 | 45.7% |
| iDP3 | 75/139 | 54.0% |

원래 DP3의 0/0은 평가 시간 안에 잡기 시도가 없었다는 뜻이므로 0% 성공률과 똑같이 취급하지 않는다. 이 결과는 DP3를 그대로 가져오는 것만으로는 충분하지 않다는 점, 그리고 pre-training한 2D 특징이 꽤 유효하다는 점을 보여준다. 2D policy도 어떤 시각 encoder를 쓰고 어떻게 학습하는지에 따라 차이가 크다.

저자는 R3M pre-training의 이점을 원인으로 추정하지만 이 표만으로 원인을 분리한 것은 아니다. 따라서 iDP3가 항상 2D보다 데이터 효율적이라고 결론 내릴 수 없으며, 학습 장면 성능과 새 조건의 일반화 성능은 나눠 해석해야 한다.

![[assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide34.png]]
*슬라이드 34. 학습 장면 네 조건에서 baseline별 성공 횟수와 시도 횟수. [영상 27:12](https://www.youtube.com/watch?v=LIMwuvrUOf0&t=1632s)*

### 내부 설계 ablation

iDP3의 세 가지 설계 선택을 같은 네 조건에서 비교했다. 성공 비율은 표의 성공과 시도 횟수로 계산한 값이다.

| 실험 | 설정 | 성공/시도 | 성공 비율 |
|---|---|---:|---:|
| 입력 점 수 | 1024점 (DP3) | 56/129 | 43.4% |
| | 2048점 | 65/128 | 50.8% |
| | 4096점 (iDP3) | 75/139 | 54.0% |
| | 8192점 | 72/132 | 54.5% |
| 시각 encoder | Linear (DP3) | 58/127 | 45.7% |
| | Conv | 49/131 | 37.4% |
| | Linear+Pyramid | 66/134 | 49.3% |
| | Conv+Pyramid (iDP3) | 75/139 | 54.0% |
| prediction horizon | 4 step (DP3) | 0/0 | 시도 없음 |
| | 8 step | 33/88 | 37.5% |
| | 16 step (iDP3) | 75/139 | 54.0% |
| | 32 step | 55/130 | 42.3% |

점 수는 1024개보다 4096개에서 좋아지지만 8192개로 늘려도 추가 이득이 뚜렷하지 않다. 전체 observation을 표현할 점이 더 필요한 것은 맞지만 많을수록 좋은 것은 아니며, 이 비교는 배경을 자동으로 제거하는 기능을 검증한 것도 아니다. 성능과 입력 크기 사이에서 4096점을 고른 근거로 읽는다.

시각 encoder에서는 convolution만 쓰면 Linear보다 오히려 낮고, pyramid를 붙이면 둘 다 올라 Conv+Pyramid가 가장 높다. 저자는 convolution을 쓰면 동작이 더 부드럽다고 설명하지만, 부드러움에 대한 정성적 관찰과 성공 횟수는 서로 다른 지표다. 따라서 convolution 하나로 센서 노이즈 문제가 해결됐다기보다 여러 층의 특징을 결합한 결과로 해석하는 것이 정확하다.

prediction horizon은 policy가 한 번에 예측하는 미래 action의 길이를 말한다. 저자는 사람 시연의 손떨림과 depth 노이즈 때문에 너무 짧은 구간은 학습하기 어려웠다고 설명한다. DP3 기본값인 4 step은 시도가 없었고, 16 step이 가장 높았으며 32 step으로 늘리면 오히려 낮아졌다. 즉 길수록 좋은 것이 아니라 시연 특성과 제어 조건에 맞는 구간을 골라야 한다.

![[assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide37.png]]
*슬라이드 37. prediction horizon 4 step부터 32 step까지의 성공 횟수 비교. [영상 29:48](https://www.youtube.com/watch?v=LIMwuvrUOf0&t=1788s)*

### 일반화 성능

일반화 실험은 앞의 소량 시연 실험과 학습 데이터가 다르다. 작업마다 시연 10개, 각 시연에 실행 10회를 담아 세 작업 합계 300 episode로 학습했다. Pick&Place와 Pour는 초기 위치를 10×10cm 안에서 무작위로 바꾼다. 이미지 DP baseline은 약한 기본 모델이 아니라 R3M을 fine-tuning한 policy이며, 조건마다 10회씩 평가했다.

| 조건 | 작업 | 이미지 DP (R3M fine-tuning) | iDP3 |
|---|---|---:|---:|
| 학습 장면 | Pick&Place | 9/10 | 9/10 |
| | Pour | 9/10 | 9/10 |
| | Wipe | 10/10 | 10/10 |
| 새 물체 | Pick&Place | 3/10 | 9/10 |
| | Pour | 1/10 | 9/10 |
| 새 시점 | Pick&Place | 2/10 | 9/10 |
| | Pour | 0/10 | 9/10 |
| 새 장면 (주방) | Pick&Place | 2/10 | 9/10 |
| | Pour | 1/10 | 9/10 |

학습 장면에서는 두 policy의 성능이 비슷하지만 새 물체, 새 시점, 주방 조건에서는 iDP3가 더 많이 성공한다. 다만 Wipe의 일반화는 평가하지 않았고, 정량적인 새 장면 비교는 주방 한 곳뿐이며 그 조건에서는 물체도 함께 바뀐다. 따라서 장면만 바꾼 단일 요인 실험으로 보거나 모든 작업과 공간에서 같은 성공률이 나왔다고 해석하지 않는다.

![[assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide38.png]]
*슬라이드 38. 학습 장면과 새 물체, 새 시점, 새 장면에서 iDP3와 이미지 DP 비교. [영상 30:42](https://www.youtube.com/watch?v=LIMwuvrUOf0&t=1842s)*

### 조건별 사례

시점 변화 사례에서 위쪽이 iDP3, 아래쪽이 이미지 DP이고 노란 선은 카메라가 움직인 trajectory다. 시험한 세 viewpoint 조건에서 iDP3는 10회 중 9회 성공했고 이미지 policy는 작업별로 0회에서 2회 성공했다. 앞의 DP3 실험은 시점을 바꾼 뒤 point cloud 변환과 crop을 수동으로 조정했지만 iDP3는 그런 추가 조정 없이 평가했다.

이것은 시험한 시점 변화에 대한 경험적인 강건성이며, 모든 회전과 카메라 자세에서 수학적으로 불변이라는 뜻은 아니다. 또 camera frame만 따로 떼어 본 ablation이 아니므로 점 수, encoder, 학습 설정이 결합된 전체 policy의 결과로 봐야 한다.

![[assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide39.png]]
*슬라이드 39. 카메라가 크게 움직여도 물체를 잡는 iDP3와 실패하는 이미지 DP. [영상 31:43](https://www.youtube.com/watch?v=LIMwuvrUOf0&t=1903s)*

물체를 바꾼 시험에서는 학습에 쓰지 않은 색과 모양의 컵과 병으로 같은 조작을 수행했다. iDP3는 Pick&Place와 Pour에서 모두 10회 중 9회, 이미지 DP는 각각 3회와 1회 성공했다. 색이나 질감보다 기하 정보에 집중하는 표현의 장점과 맞는 결과지만, 표가 직접 보여주는 것은 이 시험 물체들에서의 성공 차이다. 임의의 물체를 다루거나 학습하지 않은 새 작업을 수행했다는 뜻은 아니며 같은 작업 안에서 물체 조건이 달라진 일반화다.

아래 왼쪽은 학습한 실험실 밖의 여러 공간에서 iDP3를 실행한 정성 예시이고, 오른쪽은 이미지 DP에서 떨림이나 물체 놓침이 나타난 사례다. 이 그림은 한 장면에서 학습한 policy가 다른 생활 공간에서도 동작할 가능성을 보여준다. 다만 baseline과 비교한 정량 수치는 주방 한 곳이므로 회의실이나 사무실을 포함한 모든 장소에서 90% 성공했다는 근거는 아니다. 정성적으로 보여준 범위와 정량적으로 평가한 범위는 나눠 읽어야 한다.

![[assets/dsba-2026-physical-ai-seminar-c03-s03-dp3-idp3/slide41.png]]
*슬라이드 41. 여러 장면에서의 iDP3 실행 예와 이미지 DP의 떨림 및 놓침 사례. [영상 33:07](https://www.youtube.com/watch?v=LIMwuvrUOf0&t=1987s)*

## 결론

두 논문의 결론은 각각 다르다. DP3는 적은 시연으로 얻는 성능을, iDP3는 새 조건으로 옮길 때의 이점을 보였다.

| 논문 | 바꾼 것 | 보인 것 | 해석할 때의 주의점 |
|---|---|---|---|
| DP3 | action 생성 구조를 유지하고 입력과 encoder를 바꿨다 | 시뮬레이션 작업 대부분은 시연 10개, 실제 로봇은 시연 40개로 이미지 policy보다 높았고 시연 수별 곡선에서도 이점을 보였다 | crop 전처리의 기여가 크고, 고정 카메라와 수동 보정에 의존한다 |
| iDP3 | camera frame, 4096점, Conv+Pyramid encoder, 긴 horizon을 결합했다 | 새 주방에서 10회 중 9회 성공했다 | 이점을 좌표계 하나의 효과로 분리할 수 없고, 학습 장면에서는 fine-tuning한 2D policy가 더 높았다 |

발표자는 DP3의 시연 수별 결과와 iDP3의 일반화 결과를 같은 주장으로 묶지 않는다. 발표자 의견으로는 같은 humanoid 조건에서 pre-training한 2D policy와 3D policy의 시연 수별 성능과 일반화를 함께 비교할 필요가 있다. 센서, 수집, 보정 비용까지 측정하면 어떤 선택이 효율적인지 더 분명히 답할 수 있다.

## 한계

- DP3의 실제 로봇 비교와 입력 표현 비교는 입력과 encoder가 함께 바뀌어 특정 요소 하나의 인과 효과로 분리되지 않는다.
- DP3의 일반화 시험은 조건마다 1회이며, viewpoint 시험은 수동 재보정 후의 결과다.
- iDP3의 학습 장면 실험은 방법마다 시도 횟수가 달라 성공률을 직접 비교하기 어렵다.
- iDP3에는 camera frame만 분리한 ablation이 없고, 새 장면의 정량 평가는 주방 한 곳이며 물체도 함께 바뀐다.
- voxel과 uniform sampling의 속도 이점은 논문이 수치 없이 서술했다.
- 강의 영상은 자동 자막을 기반으로 정리했으므로 일부 수치의 작업 범위(예를 들어 BC-RNN과 IBC에 3D encoder를 적용한 비교)는 원 논문에서 확인해야 한다.

## 핵심 용어

| 용어 | 뜻 |
|---|---|
| DP3 | 단일 시점 point cloud를 64차원 특징으로 압축해 Diffusion Policy의 조건으로 쓰는 policy |
| iDP3 | DP3를 humanoid의 머리 카메라 환경으로 확장한 Improved 3D Diffusion Policy |
| sample prediction | 더해진 노이즈 대신 노이즈 없는 원래 action을 직접 예측하는 학습 방식 |
| FPS | farthest point sampling. 서로 멀리 떨어진 점을 차례로 골라 점 수를 줄이는 방법 |
| camera frame point cloud | world 좌표로 옮기지 않고 카메라를 원점으로 둔 좌표의 point cloud |
| prediction horizon | policy가 한 번에 예측하는 미래 action의 길이 |

## 관련 페이지

- [[physical-ai/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching|DSBA 세미나 C03-S01]]은 이 강의가 전제로 삼는 Diffusion Policy의 학습과 실행 방식을 자세히 설명한다.
- [[physical-ai/dsba-2026-physical-ai-seminar-c03-s02-dit-fast|DSBA 세미나 C03-S02]]는 같은 장에서 action을 예측하는 네트워크 구조와 토큰화를 다룬다.
- [[physical-ai/dsba-2026-physical-ai-seminar-ch1-quick-tour|DSBA 세미나 1편, 피지컬 AI 빠르게 둘러보기]]에서 observation, action, 제어 루프의 기본 어휘를 확인할 수 있다.
- [[physical-ai/dsba-2026-physical-ai-seminar-c02-s01-rt-1-rt-2|DSBA 세미나 C02-S01, RT-1과 RT-2]]는 이미지와 언어를 입력으로 action을 토큰으로 예측하는 접근을 다룬다.
- [[physical-ai/zhao-2023-learning-fine-grained-bimanual-manipulation|ACT와 ALOHA]]는 여러 시점의 action을 함께 예측하는 다른 imitation learning 방법이다.
- [[physical-ai/nvidia-2025-gr00t-n1-an-open-foundation|GR00T N1]]은 humanoid에서 DiT로 action을 생성하는 foundation model이다.

[강의 영상](https://www.youtube.com/watch?v=LIMwuvrUOf0)
