---
title: "[Physical AI Seminar] C03-S01: Diffusion Policy + Flow Matching"
type: video
year: 2026
category: physical-ai
raw_path: raw/videos/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching.md
raw_filename: "dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching.md"
source_collection: external
channel: "서울대학교 산업공학과 DSBA 연구실"
presenter: "고재용 석사과정"
url: "https://www.youtube.com/watch?v=GmNlbo2u_Ko"
upload_date: "2026-11-18"
duration: "PT35M29S"
tags: [physical-ai, imitation-learning, robot-learning, manipulation]
caption_source: "YouTube 한국어 자동 자막 (ko-orig, json3)"
figures:
  - id: slide11
    label: Slide 11
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching/slide11.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching-figures/slide11.png
    timestamp: "08:29"
    strategy: keyframe
    caption: "매번 우회 방향을 다시 고를 때와 여러 동작을 한 경로로 생성할 때의 차이"
    curated: true
  - id: slide18
    label: Slide 18
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching/slide18.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching-figures/slide18.png
    timestamp: "13:49"
    strategy: keyframe
    caption: "서로 다른 초기 노이즈에서 출발한 샘플이 −1과 +1 주변에 모이는 과정"
    curated: true
  - id: slide20
    label: Slide 20
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching/slide20.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching-figures/slide20.png
    timestamp: "15:44"
    strategy: keyframe
    caption: "한 번 계산한 카메라와 로봇 상태의 특징을 각 노이즈 제거 단계에 전달하는 구조"
    curated: true
  - id: slide26
    label: Slide 26
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching/slide26.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching-figures/slide26.png
    timestamp: "19:22"
    strategy: keyframe
    caption: "10Hz에서 최근 입력 2개, 예측 명령 16개, 실행 명령 8개가 차지하는 시간"
    curated: true
  - id: slide28
    label: Slide 28
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching/slide28.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching-figures/slide28.png
    timestamp: "21:15"
    strategy: keyframe
    caption: "Push-T와 Square에서 실행 길이와 입력 지연을 각각 바꾼 결과"
    curated: true
  - id: slide32
    label: Slide 32
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching/slide32.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching-figures/slide32.png
    timestamp: "23:28"
    strategy: keyframe
    caption: "네 가지 policy가 T자 블록에 접근할 때 선택한 경로"
    curated: true
  - id: slide36
    label: Slide 36
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching/slide36.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching-figures/slide36.png
    timestamp: "26:46"
    strategy: keyframe
    caption: "과제별 최고 성능과 마지막 체크포인트 10개의 평균 및 ToolHang의 예외"
    curated: true
  - id: slide37
    label: Slide 37
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching/slide37.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching-figures/slide37.png
    timestamp: "27:42"
    strategy: keyframe
    caption: "실제 로봇이 T자 블록을 미는 과정과 방법별 최종 위치"
    curated: true
  - id: slide43
    label: Slide 43
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching/slide43.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching-figures/slide43.png
    timestamp: "30:24"
    strategy: keyframe
    caption: "같은 중간점을 지나는 두 학습 경로와 그 지점에서의 평균 속도"
    curated: true
  - id: slide46
    label: Slide 46
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching/slide46.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching-figures/slide46.png
    timestamp: "32:37"
    strategy: keyframe
    caption: "ImageNet 32×32에서 모델 호출 횟수에 따른 적분 오차와 이미지 품질"
    curated: true
  - id: slide48
    label: Slide 48
    kind: figure
    file: assets/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching/slide48.png
    raw: raw/videos/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching-figures/slide48.png
    timestamp: "33:22"
    strategy: keyframe
    caption: "π₀에서 카메라와 언어 조건을 받아 명령 50개를 생성하는 구조"
    curated: true
---

## 한 줄 요약 (One-line Summary)

Diffusion Policy는 같은 장면에서 가능한 여러 동작을 표현하기 위해 미래의 로봇 명령을 묶음으로 생성한다. 강의는 이 묶음을 만드는 두 학습 목표인 노이즈 예측과 속도 예측을 비교한다.

## 1. 자료 정보 (Document Information)

| 항목 | 내용 |
|---|---|
| 발표 | 서울대학교 산업공학과 DSBA 연구실 고재용 석사과정, 2026년 11월 18일 공개, 35분 29초 |
| 주요 자료 | Chi 등의 Diffusion Policy(2023), Lipman 등의 Flow Matching for Generative Modeling(2022), Black 등의 π₀(2024) |
| 원본 | [강의 영상](https://www.youtube.com/watch?v=GmNlbo2u_Ko). 한국어 자동 자막과 발표 화면을 대조했다. |

## 2. 주요 기여 (Key Contributions)

- 같은 장면에서 장애물을 왼쪽으로 돌아도 오른쪽으로 돌아도 성공한다. 두 경로를 평균 내면 장애물을 향할 수 있다. 이 예시로 단일 값 회귀의 한계를 설명한다.
- action은 로봇이 실행할 제어 명령이다. 연속된 명령을 한꺼번에 생성하면 한 방향을 유지할 수 있고, 앞부분을 실행한 후 다시 계획하면 목표물이 움직여도 대응할 수 있다.
- 노이즈 예측과 flow matching을 같은 조건부 생성 문제로 설명한다. 전자는 더한 노이즈를 맞히고 후자는 생성 중인 값이 변하는 속도를 맞힌다.

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

policy는 센서 입력인 observation을 바탕으로 다음 명령을 정한다. Diffusion Policy의 학습 자료는 카메라 영상과 로봇 상태, 그리고 그때 사람이 실행한 명령을 기록한 시연 데이터(demonstration)다. 최근 observation의 특징을 한 번 계산해 각 노이즈 제거 단계에서 재사용한다. 실행할 때는 무작위 노이즈에서 시작해 미래의 명령 묶음인 action chunk를 얻는다.

| 구분 | 강의의 예시 |
|---|---|
| 제어 시간 | 10Hz에서 입력 2개를 보고 16개를 예측한 뒤 8개를 실행한다. 0.8초 뒤 새 입력으로 계획한다. |
| 제어기 | UR5는 10Hz 목표 위치를 125Hz로 보간한다. Franka의 중간 제어기는 약 1kHz로 목표 자세를 관절 위치로 바꾼다. |
| 생성 시간 | DDIM을 쓴 실제 로봇 실험의 본문 설정은 학습 100단계, 추론 10단계다. 발표는 RTX 3080에서 약 0.1초가 걸리며 원 논문의 부록 표 7은 추론 16단계로 표기한다고 설명한다. |
| 속도 예측 | flow matching은 노이즈에서 데이터로 이동하는 속도장을 학습한다. π₀는 카메라, 언어, 로봇 상태를 조건으로 10단계 적분을 거쳐 명령 50개를 생성한다. |

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

| 실험 | 결과와 해석 |
|---|---|
| Diffusion Policy 평가 | 4개 벤치마크, 15개 과제에서 과제별 최고 성능을 기준으로 평균 46.9%의 상대 개선을 보고한다. 상태를 입력한 ToolHang에서는 CNN형 최고 성능이 0.50으로 LSTM-GMM의 0.67보다 낮았다. |
| 실제 로봇 Push-T | 성공률은 Diffusion Policy 95%, LSTM-GMM 20%, IBC 0%다. 시야를 가리거나 블록을 옮긴 사례에서는 다음 observation으로 명령을 다시 생성했다. |
| 구조와 명령 표현 | CNN은 여러 과제에서 추가 조정 없이 작동했다. Transformer는 급격히 바뀌는 동작에 유리하나 설정에 민감했다. 위치 명령을 쓸 때의 개선 여부도 policy마다 달랐다. |
| 속도장 경로 비교 | ImageNet 32×32에서 최적수송 경로는 같은 수치 오차에 이르는 데 비교 경로의 약 60%에 해당하는 모델 호출을 사용했다. |

## 5. 한계와 향후 과제 (Limitations and Future Work)

시연 데이터가 부족하거나 품질이 낮으면 생성할 수 있는 동작도 제한된다. 명령을 묶어 실행해도 묶음을 새로 만들 때마다 모델을 여러 번 호출하므로 고속 제어에서는 지연이 남는다. 강의는 추론 단계 축소를 후속 과제로 제시하며, 이미지 생성에서 측정한 호출 횟수 절감이 로봇에서도 재현되는지는 별도 실험이 필요하다고 짚는다.

## 6. 관련 연구 (Related Work)

- [[llms/lipman-2022-flow-matching-for-generative-modeling|Flow Matching for Generative Modeling]]은 강의 후반의 속도장과 수치 적분 실험을 다룬다.
- [[physical-ai/black-2024-pi0-a-vision-language-action-flow-model|π₀]]는 학습한 속도장으로 로봇 명령을 생성한다.
- [[physical-ai/dsba-2026-physical-ai-seminar-c03-s02-dit-fast|후속 세미나 DiT와 FAST]]는 생성 목표에 이어 네트워크 구조와 명령의 토큰화를 다룬다.

## 7. 용어집 (Glossary)

| 용어 | 발표에서의 뜻 |
|---|---|
| Diffusion Policy | observation을 조건으로 명령 묶음의 노이즈를 반복해서 제거하는 policy |
| Push-T | 로봇이 T자 블록을 밀어 목표 위치와 방향에 맞추는 과제 |
| DDIM | 실제 로봇에서 노이즈 제거 단계를 줄이는 데 사용한 샘플링 방법 |
| NFE | 한 샘플을 생성하는 데 필요한 모델 함수 평가 횟수 |
| action expert | π₀에서 입력 조건을 받아 미래 명령을 생성하는 모듈 |

## 8. 그림 후보 (Figure Candidates)

| id | 시각 | 캡션 | strategy | 수록 |
|---|---|---|---|---|
| slide11 | 08:29 | 매번 우회 방향을 다시 고를 때와 여러 동작을 한 경로로 생성할 때의 차이 | keyframe | 본문 |
| slide18 | 13:49 | 서로 다른 초기 노이즈에서 출발한 샘플이 −1과 +1 주변에 모이는 과정 | keyframe | 본문 |
| slide20 | 15:44 | 한 번 계산한 카메라와 로봇 상태의 특징을 각 노이즈 제거 단계에 전달하는 구조 | keyframe | 본문 |
| slide26 | 19:22 | 10Hz에서 최근 입력 2개, 예측 명령 16개, 실행 명령 8개가 차지하는 시간 | keyframe | 본문 |
| slide28 | 21:15 | Push-T와 Square에서 실행 길이와 입력 지연을 각각 바꾼 결과 | keyframe | 본문 |
| slide32 | 23:28 | 네 가지 policy가 T자 블록에 접근할 때 선택한 경로 | keyframe | 본문 |
| slide36 | 26:46 | 과제별 최고 성능과 마지막 체크포인트 10개의 평균 및 ToolHang의 예외 | keyframe | 본문 |
| slide37 | 27:42 | 실제 로봇이 T자 블록을 미는 과정과 방법별 최종 위치 | keyframe | 본문 |
| slide43 | 30:24 | 같은 중간점을 지나는 두 학습 경로와 그 지점에서의 평균 속도 | keyframe | 본문 |
| slide46 | 32:37 | ImageNet 32×32에서 모델 호출 횟수에 따른 적분 오차와 이미지 품질 | keyframe | 본문 |
| slide48 | 33:22 | π₀에서 카메라와 언어 조건을 받아 명령 50개를 생성하는 구조 | keyframe | 본문 |
