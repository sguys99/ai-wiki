---
title: "[피지컬AI 6강] 트랜스포머 2"
type: video
year: 2026
category: llms
channel: "최용훈의 AI 강의실"
url: "https://www.youtube.com/watch?v=e05wZQMcQwk"
duration: PT1H16M37S
raw_path: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2.md
raw_filename: fairlab-2026-physical-ai-lecture-6-transformer-2.md
source_collection: external
tags: [transformer, decoder, attention, bert, lora, vision-transformer]
figures:
  - id: fig01
    label: "Frame 03:37"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig01.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig01.png
    timestamp: "03:37"
    strategy: keyframe
    caption: "디코더가 이전 출력과 인코더의 모든 위치를 조건으로 다음 토큰의 확률을 계산하는 구조"
    curated: true
  - id: fig02
    label: "Frame 08:17"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig02.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig02.png
    timestamp: "08:17"
    strategy: keyframe
    caption: "둘째 입력 위치가 두 value에 0.2와 0.8을 주고 나머지 세 위치를 가리는 계산"
    curated: true
  - id: fig03
    label: "Frame 11:18"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig03.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig03.png
    timestamp: "11:18"
    strategy: keyframe
    caption: "현재 번역문에서 만든 query와 원문에서 만든 key 및 value가 만나는 하위층"
    curated: true
  - id: fig04
    label: "Frame 15:23"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig04.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig04.png
    timestamp: "15:23"
    strategy: keyframe
    caption: "위치별 신경망과 잔차 연결을 포함한 디코더 블록의 반복"
    curated: true
  - id: fig05
    label: "Frame 19:08"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig05.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig05.png
    timestamp: "19:08"
    strategy: keyframe
    caption: "마지막 디코더 블록 위에 놓인 어휘 투영과 softmax"
    curated: true
  - id: fig06
    label: "Frame 25:43"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig06.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig06.png
    timestamp: "25:43"
    strategy: keyframe
    caption: "첫 단어 후보 두 개에서 뻗은 네 경로의 누적 확률 비교"
    curated: true
  - id: fig07
    label: "Frame 28:50"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig07.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig07.png
    timestamp: "28:50"
    strategy: keyframe
    caption: "영어 네 단어와 한국어 정답을 서로 다른 어휘에서 읽는 번역 예시"
    curated: true
  - id: fig08
    label: "Frame 32:39"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig08.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig08.png
    timestamp: "32:39"
    strategy: keyframe
    caption: "한 칸 이동한 입력 위에서 다섯 위치의 예측 분포와 정답을 짝짓는 학습"
    curated: true
  - id: fig09
    label: "Frame 35:15"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig09.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig09.png
    timestamp: "35:15"
    strategy: keyframe
    caption: "시작 토큰에서 얻은 첫 확률 분포와 첫 번째 선택"
    curated: true
  - id: fig10
    label: "Frame 37:08"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig10.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig10.png
    timestamp: "37:08"
    strategy: keyframe
    caption: "선택한 한국어 토큰을 입력으로 되돌려 종료 토큰까지 번역하는 과정"
    curated: true
  - id: fig11
    label: "Frame 38:43"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig11.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig11.png
    timestamp: "38:43"
    strategy: keyframe
    caption: "인코더와 교차 연결을 제거한 디코더 전용 구조"
    curated: true
  - id: fig12
    label: "Frame 41:42"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig12.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig12.png
    timestamp: "41:42"
    strategy: keyframe
    caption: "원문과 정답을 잇고 번역 위치의 손실을 구하는 디코더 전용 학습"
    curated: true
  - id: fig13
    label: "Frame 43:29"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig13.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig13.png
    timestamp: "43:29"
    strategy: keyframe
    caption: "영어 접두부 뒤에 한국어 토큰을 이어 쓰는 디코더 전용 추론"
    curated: true
  - id: fig14
    label: "Frame 45:30"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig14.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig14.png
    timestamp: "45:30"
    strategy: keyframe
    caption: "같은 시구에서 다음 단어를 예측하는 GPT와 가린 단어를 복원하는 BERT"
    curated: true
  - id: fig15
    label: "Frame 46:59"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig15.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig15.png
    timestamp: "46:59"
    strategy: keyframe
    caption: "어휘 점수를 온도로 나눈 뒤 확률 분포를 구하는 디코딩 식"
    curated: true
  - id: fig16
    label: "Frame 50:40"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig16.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig16.png
    timestamp: "50:40"
    strategy: keyframe
    caption: "두 문장의 토큰과 문장 구분 및 위치 임베딩을 더하는 BERT 입력"
    curated: true
  - id: fig17
    label: "Frame 52:22"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig17.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig17.png
    timestamp: "52:22"
    strategy: keyframe
    caption: "선택한 위치의 입력을 세 방식으로 바꾸고 원래 단어를 예측하는 학습"
    curated: true
  - id: fig18
    label: "Frame 53:35"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig18.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig18.png
    timestamp: "53:35"
    strategy: keyframe
    caption: "분류 토큰으로 두 번째 문장이 첫 문장 다음에 오는지 예측하는 과제"
    curated: true
  - id: fig19
    label: "Frame 55:10"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig19.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig19.png
    timestamp: "55:10"
    strategy: keyframe
    caption: "GPT-3의 문맥 길이와 모델 너비, 헤드 수, 학습 토큰 수"
    curated: true
  - id: fig20
    label: "Frame 01:00:44"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig20.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig20.png
    timestamp: "01:00:44"
    strategy: keyframe
    caption: "지도 데이터와 선호 데이터를 사용하는 학습 절차 및 갱신 범위 비교"
    curated: true
  - id: fig21
    label: "Frame 01:02:37"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig21.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig21.png
    timestamp: "01:02:37"
    strategy: keyframe
    caption: "동결한 가중치 옆에서 작은 두 행렬의 곱으로 변화를 학습하는 LoRA"
    curated: true
  - id: fig22
    label: "Frame 01:03:48"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig22.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig22.png
    timestamp: "01:03:48"
    strategy: keyframe
    caption: "어댑터 내부의 축소와 확장 투영을 건너뛰는 잔차 경로"
    curated: true
  - id: fig23
    label: "Frame 01:10:56"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig23.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig23.png
    timestamp: "01:10:56"
    strategy: keyframe
    caption: "이미지 패치를 벡터로 투영하고 분류 토큰의 출력으로 클래스를 예측하는 ViT"
    curated: true
  - id: fig24
    label: "Frame 01:12:50"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig24.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig24.png
    timestamp: "01:12:50"
    strategy: keyframe
    caption: "두 학습 데이터 조건에서의 ViT 정확도와 TPU 사용량"
    curated: true
  - id: fig25
    label: "Frame 01:16:13"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig25.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-6-transformer-2-figures/fig25.png
    timestamp: "01:16:13"
    strategy: keyframe
    caption: "멀리 떨어진 이미지 패치 사이의 관계를 설명하는 예시"
    curated: true
---

## 한 줄 요약 (One-line Summary)

영한 번역에서 정답을 한 칸 옮겨 학습하는 과정과 실제 출력을 되먹이는 추론을 같은 도식으로 대조하고, 같은 Transformer 블록을 언어 모델과 이미지 분류기에 적용하는 방법을 설명한다.

## 1. 자료 정보 (Document Information)

최용훈의 AI 강의실에서 2026년 3월 23일 공개한 피지컬AI 6강이다. 한국어 자동 자막과 화면의 수식 및 표를 대조했다. 개인 필기 「Transformer2」에서 표시한 causal mask, 교차 attention의 캐시, 출력 투영, 이미지 패치의 차원을 위키에서 계산으로 풀었다. [강의](https://www.youtube.com/watch?v=e05wZQMcQwk) / [강의 필기](https://app.notion.com/p/kmyu99/Transformer2-3d56150bf13c801ba609fdc511956b99)

## 2. 주요 기여 (Key Contributions)

| 영상 구간 | 강의가 다루는 내용 |
|---|---|
| 시작~22분 | 조건부 확률, 미래 토큰 차단, 원문 참조, 위치별 신경망과 출력층을 디코더 구조도에서 찾는다. |
| 22~38분 | 빔 탐색의 두 단계 누적 확률을 계산한다. 영한 번역의 학습과 추론을 별개의 그림으로 전개한다. |
| 38~48분 | 원문을 접두부로 읽는 디코더 전용 구조를 설명하고 다음 토큰 예측, 빈칸 복원, 온도에 따른 선택을 비교한다. |
| 48~57분 | BERT의 입력과 두 학습 과제, GPT-3의 규모, 이후 생성 모델의 사례를 소개한다. |
| 57~64분 | 전체 가중치 갱신, 선호도 학습, 일부 파라미터만 학습하는 방법을 비교한다. |
| 64분~종료 | 패치 투영에서 분류까지 ViT를 따라가고 학습 데이터 규모와 연산 비용을 함께 읽는다. |

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

인코더는 원문 전체를 위치별 벡터로 표현한다. 디코더의 masked self-attention은 이미 받은 번역 토큰만 섞고, cross-attention은 그 결과를 query로 사용해 영어 원문의 key와 value를 읽는다. 디코더 각 층은 같은 인코더 출력을 받아 층별 가중치로 투영한다. 번역 중 원문이 같으면 해당 층의 원문 투영을 재사용할 수 있다.

학습에서는 시작 토큰 뒤에 정답을 이어 입력을 구성한다. 각 자리에서 목표 토큰을 한 칸 앞당겨 대조하므로 미래 자리의 점수를 softmax 전에 가려야 한다. 한 위치의 교차 엔트로피는 모델이 그 위치의 정답에 준 확률의 음의 로그다. 여러 위치의 손실을 합쳐 역전파한다. 추론에서는 그 자리에 입력할 번역문을 직접 생성한다.

디코더 전용 모델은 영어와 번역문을 한 시퀀스로 읽을 수 있다. BERT는 양방향 문맥을 이용해 선택한 토큰의 원래 값을 복원한다. ViT는 이미지를 패치로 나누고 각 패치를 같은 너비의 토큰으로 투영해 인코더에 공급한다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

| 강의 자료 | 화면에서 확인한 값 | 해석 |
|---|---|---|
| 두 단계 빔 탐색 | ‘나는 밥을’ 0.20, ‘너는 라면을’ 0.21 | 첫 단계에서 덜 유력했던 ‘너는’이 두 단계 누적으로 앞선다. |
| 영한 번역 예시 | 원문 4자리, 번역 손실 5자리 | 마지막 목표는 EOS이며 각 자리에서 한국어 어휘 전체에 확률을 배정한다. |
| BERT 빈칸 복원 | 15% 선택 후 80%, 10%, 10%로 구분 | 세 비율의 분모는 선택된 위치 수다. |
| GPT-3 | 96층, 96헤드, 너비 12,288, 최대 2,048토큰 | 강의가 제시한 1,750억 파라미터 모델 설정이다. |
| ViT-L/16의 ImageNet 정확도 | JFT 학습 87.76%, ImageNet-21K 학습 85.30% | 같은 모델에서 학습 데이터 조건을 구분해 읽을 수 있다. |
| ViT-H/14 | ImageNet 정확도 88.55%, TPUv3 2,500코어일 | 정확도와 함께 학습에 사용한 연산량도 제시한다. |

## 5. 한계와 향후 과제 (Limitations and Future Work)

번역과 빔 탐색의 확률은 계산 원리를 설명하는 예시다. 자동 자막에는 기술 용어와 숫자의 인식 오류가 있어 수치는 화면을 우선했다. ViT의 패치 수는 입력 해상도와 패치 한 변의 길이로 결정되므로 강의에서 든 256개를 고정 설정으로 읽지 않는다.

## 6. 관련 연구 (Related Work)

5강은 인코더에서 한 헤드의 가중합과 여러 헤드의 결합을 전개한다. 6강은 그 인코더의 마지막 출력이 디코더로 넘어가는 지점부터 이어진다. [[llms/fairlab-2026-physical-ai-lecture-5-transformer-1|피지컬AI 5강]]

## 7. 용어집 (Glossary)

| 용어 | 이 강의에서의 뜻 |
|---|---|
| teacher forcing | 직전 정답을 다음 위치의 입력으로 주는 학습 방식 |
| causal mask | 각 query가 미래 key를 읽지 못하도록 점수에 적용하는 마스크 |
| cross-attention | 한 시퀀스에서 만든 query로 다른 시퀀스의 내용을 읽는 연산 |
| weight tying | 입력 임베딩과 출력 투영에 같은 파라미터를 사용하는 방법 |
| beam width | 탐색할 때 한 단계 뒤에도 유지할 접두부 후보 수 |
| patch embedding | 패치의 픽셀을 모델 너비의 벡터로 투영한 표현 |

## 8. 그림 후보 (Figure Candidates)

| id | 영상 시각 | 장면 | 추출 방식 | 선정 |
|---|---|---|---|---|
| fig01 | 03:37 | 디코더가 이전 출력과 인코더의 모든 위치를 조건으로 다음 토큰의 확률을 계산하는 구조 | keyframe | 본문 수록 |
| fig02 | 08:17 | 둘째 입력 위치가 두 value에 0.2와 0.8을 주고 나머지 세 위치를 가리는 계산 | keyframe | 본문 수록 |
| fig03 | 11:18 | 현재 번역문에서 만든 query와 원문에서 만든 key 및 value가 만나는 하위층 | keyframe | 본문 수록 |
| fig04 | 15:23 | 위치별 신경망과 잔차 연결을 포함한 디코더 블록의 반복 | keyframe | 본문 수록 |
| fig05 | 19:08 | 마지막 디코더 블록 위에 놓인 어휘 투영과 softmax | keyframe | 본문 수록 |
| fig06 | 25:43 | 첫 단어 후보 두 개에서 뻗은 네 경로의 누적 확률 비교 | keyframe | 본문 수록 |
| fig07 | 28:50 | 영어 네 단어와 한국어 정답을 서로 다른 어휘에서 읽는 번역 예시 | keyframe | 본문 수록 |
| fig08 | 32:39 | 한 칸 이동한 입력 위에서 다섯 위치의 예측 분포와 정답을 짝짓는 학습 | keyframe | 본문 수록 |
| fig09 | 35:15 | 시작 토큰에서 얻은 첫 확률 분포와 첫 번째 선택 | keyframe | 본문 수록 |
| fig10 | 37:08 | 선택한 한국어 토큰을 입력으로 되돌려 종료 토큰까지 번역하는 과정 | keyframe | 본문 수록 |
| fig11 | 38:43 | 인코더와 교차 연결을 제거한 디코더 전용 구조 | keyframe | 본문 수록 |
| fig12 | 41:42 | 원문과 정답을 잇고 번역 위치의 손실을 구하는 디코더 전용 학습 | keyframe | 본문 수록 |
| fig13 | 43:29 | 영어 접두부 뒤에 한국어 토큰을 이어 쓰는 디코더 전용 추론 | keyframe | 본문 수록 |
| fig14 | 45:30 | 같은 시구에서 다음 단어를 예측하는 GPT와 가린 단어를 복원하는 BERT | keyframe | 본문 수록 |
| fig15 | 46:59 | 어휘 점수를 온도로 나눈 뒤 확률 분포를 구하는 디코딩 식 | keyframe | 본문 수록 |
| fig16 | 50:40 | 두 문장의 토큰과 문장 구분 및 위치 임베딩을 더하는 BERT 입력 | keyframe | 본문 수록 |
| fig17 | 52:22 | 선택한 위치의 입력을 세 방식으로 바꾸고 원래 단어를 예측하는 학습 | keyframe | 본문 수록 |
| fig18 | 53:35 | 분류 토큰으로 두 번째 문장이 첫 문장 다음에 오는지 예측하는 과제 | keyframe | 본문 수록 |
| fig19 | 55:10 | GPT-3의 문맥 길이와 모델 너비, 헤드 수, 학습 토큰 수 | keyframe | 본문 수록 |
| fig20 | 01:00:44 | 지도 데이터와 선호 데이터를 사용하는 학습 절차 및 갱신 범위 비교 | keyframe | 본문 수록 |
| fig21 | 01:02:37 | 동결한 가중치 옆에서 작은 두 행렬의 곱으로 변화를 학습하는 LoRA | keyframe | 본문 수록 |
| fig22 | 01:03:48 | 어댑터 내부의 축소와 확장 투영을 건너뛰는 잔차 경로 | keyframe | 본문 수록 |
| fig23 | 01:10:56 | 이미지 패치를 벡터로 투영하고 분류 토큰의 출력으로 클래스를 예측하는 ViT | keyframe | 본문 수록 |
| fig24 | 01:12:50 | 두 학습 데이터 조건에서의 ViT 정확도와 TPU 사용량 | keyframe | 본문 수록 |
| fig25 | 01:16:13 | 멀리 떨어진 이미지 패치 사이의 관계를 설명하는 예시 | keyframe | 본문 수록 |
