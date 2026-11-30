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
source: dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching.md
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

## 요약

장애물을 왼쪽으로 돌아간 시연과 오른쪽으로 돌아간 시연은 모두 로봇이 배울 만한 성공 사례다. 그런데 두 시연에서 다음 위치를 하나씩 뽑아 평균을 내면 장애물 한가운데를 가리킬 수 있다. 서울대학교 DSBA 연구실 고재용의 이 세미나는 이 예시에서 출발해, 가능한 동작 중 하나를 고르고 환경이 바뀌면 그 선택을 수정하는 로봇 제어 방법을 설명한다.

Diffusion Policy는 무작위 노이즈에서 시작해 연속된 제어 명령을 함께 생성한다. 로봇은 그중 앞부분을 실행한 뒤 카메라로 다시 보고 계획을 고친다. 강의 후반에는 노이즈를 예측하는 학습과 생성 중인 값의 변화 속도를 예측하는 **flow matching**을 비교하고, π₀가 속도 예측을 로봇 제어에 어떻게 쓰는지 살펴본다. [DSBA 세미나 C03-S01, 35분 29초](https://www.youtube.com/watch?v=GmNlbo2u_Ko)

## 같은 장면에서 여러 동작이 정답인 이유

policy는 로봇이 센서 입력을 보고 다음 제어 명령을 정하는 함수다. 이때 입력을 observation, 출력 명령을 action이라고 한다. 사람이 로봇 팔을 움직여 만든 시연 데이터(demonstration)에는 카메라 영상과 로봇 상태, 그때 내린 명령이 짝지어 기록된다. 예를 들어 실제 Push-T 과제에서는 10Hz로 촬영한 두 카메라의 영상과 136회의 시연을 사용했다.

발표에서 로봇 팔에 내리는 명령은 팔 끝의 목표 위치와 자세다. 저수준 제어기가 이 목표를 따라 모터를 움직인다. 평면에서 블록을 미는 Push-T라면 다음 위치를 두 좌표로 표현할 수 있다. 한 팔의 위치 3개, 회전 3개, 그리퍼 1개를 명령하는 예라면 한 시점에 7개 값이 필요하다. 이 표현으로 양팔을 제어하면 14개가 된다.

같은 장면에서도 물체에 접근할 방향과 작업 순서는 여러 가지다. 장애물을 어느 쪽으로 돌아도 목표에 도달하고, 블록 두 개를 각각 지정된 칸에 넣는 작업은 어느 블록부터 밀어도 완성된다. 그런데 하나의 출력을 예측하고 평균제곱오차(MSE)를 최소화하면 두 정답의 중간값이 유리하다. 두 블록 사이로 팔을 뻗는 명령은 수치상 오차가 작더라도 어느 블록도 밀지 못한다.

매 시점마다 가능한 명령 중 하나를 새로 고르는 방법에도 문제가 있다. 처음에는 위로 우회하다 다음 시점에는 아래로 우회하면 동작이 이어지지 않는다. **action chunk**는 시간순으로 실행할 미래의 명령을 한 묶음으로 표현한다. 묶음 전체를 함께 생성하면 첫 동작과 뒤따르는 동작이 같은 우회 경로를 따를 수 있다.

![[assets/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching/slide11.png]]
*슬라이드 11. 매번 우회 방향을 다시 고를 때와 여러 동작을 한 경로로 생성할 때의 차이. [영상 08:29](https://www.youtube.com/watch?v=GmNlbo2u_Ko&t=509s)*

## 노이즈 예측으로 여러 경로를 생성하는 원리

Diffusion Policy도 MSE로 학습한다. 단일 값 회귀와 다른 결과가 나오는 이유는 오차를 계산하는 대상에 있다. 단일 값 회귀에서는 주어진 장면에서 최종 명령 하나를 맞힌다. Diffusion Policy의 학습에서는 시연의 명령 묶음에 양을 바꿔 가며 노이즈를 더하고, 모델에 섞인 값과 노이즈 수준을 함께 보여 준다. 정답으로 삼는 값은 방금 더한 노이즈이므로 학습 과정에서 정확히 알 수 있다.

강의는 정답이 −1과 +1 두 곳에 있는 예로 차이를 보여 준다. 그림 왼쪽의 선 하나가 초기 노이즈 하나에서 출발한 생성 과정을 뜻한다. 오른쪽에서 최종값의 개수를 세면 가운데 0 부근은 거의 비고 두 정답 주변에 결과가 모인다. 같은 장면에서 서로 다른 경로를 생성할 수 있다는 뜻이며, 두 경로가 반드시 같은 횟수로 나온다는 보장은 없다.

![[assets/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching/slide18.png]]
*슬라이드 18. 서로 다른 초기 노이즈에서 출발한 샘플이 −1과 +1 주변에 모이는 과정. [영상 13:49](https://www.youtube.com/watch?v=GmNlbo2u_Ko&t=829s)*

| 단계 | 사용할 수 있는 정보 | 모델이 하는 일 |
|---|---|---|
| 학습 | 최근 observation, 사람이 실행한 명령 묶음, 더한 노이즈와 그 수준 | 변형된 묶음에서 노이즈를 예측하고 실제로 더한 값과 오차를 구한다. |
| 묶음 생성 | 최근 observation과 무작위 노이즈 | 현재 묶음의 노이즈를 예측해 묶음을 갱신한다. 여러 단계를 거치면 실행 가능한 명령열을 얻는다. |
| 실행 후 재계획 | 앞부분을 실행한 뒤의 새 영상과 상태 | 새 조건으로 다음 묶음을 생성해 목표나 물체의 위치 변화를 반영한다. |

한 묶음을 생성하는 동안 카메라 입력은 고정된다. 따라서 영상과 로봇 상태의 특징은 한 번만 계산하고 각 노이즈 제거 단계에서 다시 사용할 수 있다. 그림에서 위쪽의 한 입력이 아래쪽 여러 단계로 갈라지는 이유다. 로봇이 움직인 뒤 새 묶음을 요청하면 그때는 최신 영상으로 특징을 다시 계산한다.

![[assets/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching/slide20.png]]
*슬라이드 20. 한 번 계산한 카메라와 로봇 상태의 특징을 각 노이즈 제거 단계에 전달하는 구조. [영상 15:44](https://www.youtube.com/watch?v=GmNlbo2u_Ko&t=944s)*

## 얼마나 예측하고 언제 다시 볼 것인가

모델 안에서 명령이 만들어지는 시간과 로봇이 실제로 움직이는 시간은 따로 흐른다. 예를 들어 노이즈를 열 번 제거하는 동안 계산 대상은 같은 미래 명령 묶음이다. 이 열 번을 로봇이 열 동작을 실행한 것으로 세면 예측 길이와 실행 주기를 혼동하게 된다.

| 기호 | 무엇을 세는가 | 슬라이드의 10Hz 설정 |
|---|---|---|
| $T_o$ | 입력으로 쓸 최근 observation 수 | 직전과 현재의 입력 2개 |
| $T_p$ | 한 번에 예측할 명령 수 | 16개, 1.6초 분량 |
| $T_a$ | 새 입력을 받기 전에 실제 실행할 명령 수 | 앞의 8개, 0.8초 분량 |

![[assets/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching/slide26.png]]
*슬라이드 26. 10Hz에서 최근 입력 2개, 예측 명령 16개, 실행 명령 8개가 차지하는 시간. [영상 19:22](https://www.youtube.com/watch?v=GmNlbo2u_Ko&t=1162s)*

그림의 옅은색 뒷부분은 처음 계획할 때 함께 생성하지만 이번에는 실행하지 않는 명령이다. 예를 들어 목표물이 이동하면 0.8초 뒤에 얻은 영상에는 바뀐 위치가 보인다. 로봇은 그 위치에 맞춘 새 묶음을 생성한다. 미리 여러 동작을 함께 계획하면 우회 방향을 유지하기 쉽고, 실제 실행 구간을 더 짧게 두면 낡은 계획을 일찍 교체할 수 있다.

실행 구간이 짧을수록 새 입력을 자주 반영하는 대신 더 자주 추론해야 한다. 슬라이드 28의 왼쪽 그래프는 Push-T와 Square에서 한 번에 실행할 명령 수를 바꾼 결과다. 두 과제는 8단계 부근에서 상대 성능이 높았다. 오른쪽 그래프에서는 입력에 지연을 늘릴 때의 성능을 따로 측정했다. 따라서 두 그래프의 가로축은 각각 실행 길이와 지연으로 읽어야 한다.

![[assets/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching/slide28.png]]
*슬라이드 28. Push-T와 Square에서 실행 길이와 입력 지연을 각각 바꾼 결과. [영상 21:15](https://www.youtube.com/watch?v=GmNlbo2u_Ko&t=1275s)*

실제 장비에서는 policy의 갱신 주기와 제어기의 구동 주기도 다르다. 강의의 UR5는 10Hz 목표 위치를 125Hz로 선형 보간해 전달한다. Franka에서는 약 1kHz의 중간 제어기가 목표 자세를 관절 위치로 변환한다. 저수준 제어기는 다음 묶음을 계산하는 동안에도 이미 받은 명령을 실행할 수 있다.

## 경로 선택과 실제 로봇에서의 성능

Push-T는 T자 블록을 밀어 지정된 위치와 방향에 맞추는 과제다. 아래 그림에서는 각 방법이 여러 번 실행한 경로를 겹쳐 표시했다. Diffusion Policy는 서로 다른 실행에서 블록 양쪽을 이용하면서도 한 실행 안에서는 선택한 경로를 이어 갔다. LSTM-GMM과 IBC는 한쪽으로 치우쳤고, BET에서는 접근 방향이 도중에 바뀌는 사례가 보인다.

![[assets/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching/slide32.png]]
*슬라이드 32. 네 가지 policy가 T자 블록에 접근할 때 선택한 경로. [영상 23:28](https://www.youtube.com/watch?v=GmNlbo2u_Ko&t=1408s)*

논문이 보고한 **평균 상대 개선율 46.9%**는 4개 벤치마크의 15개 과제에서 과제별 최고 성능을 기준으로 계산한 수치다. 슬라이드 표에서는 각 칸의 앞 숫자가 최고 성능, 뒤 숫자가 마지막 체크포인트 10개의 평균이다. 같은 ToolHang 상태 입력을 사용해도 CNN형은 0.50/0.30, Transformer형은 1.00/0.87, LSTM-GMM은 0.67/0.31이다. 평균 개선과 개별 과제에서의 순위는 이렇게 함께 읽어야 한다.

![[assets/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching/slide36.png]]
*슬라이드 36. 과제별 최고 성능과 마지막 체크포인트 10개의 평균 및 ToolHang의 예외. [영상 26:46](https://www.youtube.com/watch?v=GmNlbo2u_Ko&t=1606s)*

모델 구조와 명령 표현에 따라서도 결과가 달랐다. 발표자는 여러 과제에서 별도 조정 없이 잘 동작한 CNN을 첫 선택으로 제시한다. 빠르게 바뀌는 동작에서는 Transformer가 도움이 됐지만 학습 설정에 더 민감했다. Square와 Kitchen에서 속도 명령을 목표 위치 명령으로 교체했을 때 Diffusion Policy의 성능은 높아졌고, 비교 대상인 LSTM-GMM과 BET의 성능은 낮아졌다. 발표는 같은 장면에서 가능한 목표 위치가 여럿이라는 점을 한 가지 설명으로 제시한다.

실제 로봇 Push-T에서 측정한 지표는 과제를 끝낸 비율이다. Diffusion Policy의 성공률은 95%, LSTM-GMM은 20%, IBC는 0%였다. LSTM-GMM은 20회 중 8회에 블록 근처에서 멈췄고 IBC는 20회 중 6회에 일찍 밀기를 끝냈다. 오른쪽 끝 열은 여러 실행의 마지막 상태를 겹친 모습으로, 중간까지 비슷해 보이던 동작이 목표에서 얼마나 멀리 끝났는지 보여 준다.

![[assets/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching/slide37.png]]
*슬라이드 37. 실제 로봇이 T자 블록을 미는 과정과 방법별 최종 위치. [영상 27:42](https://www.youtube.com/watch?v=GmNlbo2u_Ko&t=1662s)*

재계획의 효과는 외부에서 작업을 방해한 사례에서도 드러났다. 카메라 시야를 잠시 가리거나, 블록을 미는 도중 또는 마무리 단계에서 블록을 옮긴 뒤 로봇이 새 장면으로 계획을 고쳐 작업을 이어 갔다. 반응 속도에는 새 묶음을 계산하는 시간도 영향을 준다. 강의에 따르면 실제 로봇에서는 DDIM으로 추론 단계를 줄여 RTX 3080에서 약 0.1초가 걸렸다. 슬라이드 38은 논문 본문의 학습 100단계와 실제 로봇 추론 10단계를 인용하면서, 부록 표 7에는 추론이 16단계로 적혀 있다고 표시한다. [영상 28:19](https://www.youtube.com/watch?v=GmNlbo2u_Ko&t=1699s)

## 속도를 학습해 명령 묶음을 만드는 방법

flow matching의 학습에서는 출발점인 무작위 노이즈와 도착점인 시연의 명령 묶음을 한 쌍 고른다. 두 점을 잇는 직선 경로에서 임의의 생성 시각 $\tau$를 택하면, 그 시각의 중간값과 목표 속도를 계산할 수 있다. 모델은 중간값과 생성 시각을 받아 속도를 예측하고 목표 속도와의 MSE를 줄인다. 여기서 속도는 생성 중인 명령 배열이 어떻게 변하는지를 나타낸다. 로봇 팔이 실제 공간에서 움직이는 속도와 단위가 다르다.

여러 학습 경로가 한 점을 지나면 그 점에 목표 속도가 여럿 생긴다. 슬라이드 43에서 두 화살표의 평균인 빨간 화살표는 그 위치에서 다음에 움직일 방향이다. 이 평균을 취해도 두 블록 사이로 팔을 뻗는 문제는 생기지 않는다. 현재 위치에서 조금 이동한 뒤에는 새 위치와 시각에서 속도를 다시 구하기 때문이다. 서로 다른 초기 노이즈에서 출발한 샘플들은 이런 국소적인 이동을 반복하면서 서로 다른 도착점에 이를 수 있다.

![[assets/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching/slide43.png]]
*슬라이드 43. 같은 중간점을 지나는 두 학습 경로와 그 지점에서의 평균 속도. [영상 30:24](https://www.youtube.com/watch?v=GmNlbo2u_Ko&t=1824s)*

| 비교 기준 | 강의에서 다룬 Diffusion Policy | flow matching |
|---|---|---|
| 학습 목표 | 명령 묶음에 더한 노이즈 | 생성 경로의 중간점에서 값을 변화시키는 속도 |
| 생성 방법 | 예측한 노이즈로 명령 묶음을 여러 번 갱신 | 현재 속도로 조금 이동하고 새 위치의 속도를 다시 계산해 적분 |
| 경로 설계 | 노이즈를 더하는 일정에 따라 정해지는 경로 | diffusion 경로도, 노이즈와 데이터를 곧게 잇는 최적수송 경로도 선택 가능 |

경로 선택은 같은 수치 오차에 도달하는 데 필요한 모델 호출 횟수(NFE)를 바꾼다. 아래 그림의 첫 그래프는 적분 오차, 나머지는 생성 이미지의 품질 지표인 FID를 보여 준다. 강의가 인용한 ImageNet 32×32 실험에서 최적수송 경로는 같은 오차에 도달하는 데 비교 경로 호출 횟수의 약 60%를 사용했다. 로봇에서 추론 시간이 얼마나 줄어드는지는 이 이미지 실험만으로 알 수 없다.

![[assets/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching/slide46.png]]
*슬라이드 46. ImageNet 32×32에서 모델 호출 횟수에 따른 적분 오차와 이미지 품질. [영상 32:37](https://www.youtube.com/watch?v=GmNlbo2u_Ko&t=1957s)*

## π₀에서 생성과 실행을 연결하는 방법

π₀는 카메라 영상과 언어 지시, 로봇 상태에서 얻은 조건을 action expert에 전달한다. action expert는 이 조건 아래에서 무작위 노이즈를 미래의 명령 묶음으로 바꾸는 모듈이다. 강의에 나온 설정에서는 10번의 적분으로 명령 50개를 함께 생성한다. 명령을 50개 생성해도 재계획 시점은 장비마다 다르다. 20Hz 로봇은 앞의 16개를 실행한 뒤, 50Hz 로봇은 25개를 실행한 뒤 다시 추론한다.

![[assets/dsba-2026-physical-ai-seminar-c03-s01-diffusion-policy-flow-matching/slide48.png]]
*슬라이드 48. π₀에서 카메라와 언어 조건을 받아 명령 50개를 생성하는 구조. [영상 33:22](https://www.youtube.com/watch?v=GmNlbo2u_Ko&t=2002s)*

이 방법에도 두 가지 제약이 남는다. 먼저 사람이 보여 준 동작을 학습하므로 시연이 부족하거나 품질이 낮으면 가능한 경로를 충분히 배우기 어렵다. 또한 새 묶음마다 계산을 반복하므로 빠르게 변하는 상황에서는 추론 지연이 대응을 늦출 수 있다. 발표는 노이즈 일정과 적분 방법을 바꾸거나 더 적은 단계로 생성하는 모델을 쓰는 방향을 후속 과제로 제시한다.

## 핵심 용어

| 용어 | 뜻 |
|---|---|
| Diffusion Policy | 최근 센서 입력을 조건으로 노이즈를 제거해 미래 명령을 함께 생성하는 방법 |
| Push-T | 로봇이 T자 블록을 목표 자세까지 밀어 옮기는 과제 |
| DDIM | 학습한 노이즈 예측기를 사용해 더 적은 단계로 생성할 수 있는 샘플링 방법 |
| NFE | 샘플 하나를 생성하는 동안 모델 함수를 평가한 횟수 |
| action expert | π₀에서 입력 조건을 참고해 연속 명령 묶음을 생성하는 모듈 |

## 관련 페이지

- [[llms/lipman-2022-flow-matching-for-generative-modeling|Flow Matching for Generative Modeling]]에서 속도 회귀와 최적수송 경로를 이미지 생성 실험과 함께 살펴볼 수 있다.
- [[physical-ai/black-2024-pi0-a-vision-language-action-flow-model|π₀ 논문 해설]]은 세미나의 마지막 예시를 로봇별 데이터와 평가 과제까지 확장한다.
- [[physical-ai/dsba-2026-physical-ai-seminar-c03-s02-dit-fast|DSBA 세미나 C03-S02]]는 여기서 다룬 학습 목표를 복습하고 DiT의 네트워크 구조와 FAST의 명령 압축으로 이어진다.
