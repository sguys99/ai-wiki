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
source: fairlab-2026-physical-ai-lecture-6-transformer-2.md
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

## 요약

‘dreams make everything possible’을 ‘꿈은 무엇이든 가능케 해’로 번역할 때, 디코더가 처음 고를 후보는 한국어 어휘 전체다. 영어 네 단어는 이미 모두 읽을 수 있다. 한국어 쪽에 주어진 것은 번역을 시작한다는 표시 하나뿐이다. 인코더는 영어 네 자리의 정보를 준비하고, 디코더는 그 정보와 시작 표시로 한국어 어휘의 확률 분포 하나를 만든다. ‘꿈은’을 선택하면 그때부터 ‘꿈은’도 다음 단어를 고르는 단서가 된다.

강의 전반은 **같은 디코더가 학습 때는 다섯 자리의 분포를 한꺼번에 계산하고, 번역할 때는 한 자리씩 계산하는 이유**를 이 문장으로 설명한다. 후반은 구조에서 무엇을 남기느냐에 따라 GPT의 이어 쓰기, BERT의 빈칸 복원, ViT의 이미지 분류가 어떻게 달라지는지 보여 준다. [강의 영상](https://www.youtube.com/watch?v=e05wZQMcQwk)

| 영상에서 다시 볼 곳 | 시작 장면 |
|---|---|
| [디코더와 목적함수](https://www.youtube.com/watch?v=e05wZQMcQwk&t=52s) | 다음 토큰의 조건부 확률 |
| [빔 탐색](https://www.youtube.com/watch?v=e05wZQMcQwk&t=1360s) | 여러 후보의 확률을 누적하는 예시 |
| [영한 번역](https://www.youtube.com/watch?v=e05wZQMcQwk&t=1560s) | 학습과 추론의 입력 차이 |
| [디코더 전용 구조](https://www.youtube.com/watch?v=e05wZQMcQwk&t=2267s) | 인코더를 없앤 번역기 |
| [언어 모델](https://www.youtube.com/watch?v=e05wZQMcQwk&t=2647s) | GPT와 BERT가 예측하는 위치 |
| [모델 추가 학습](https://www.youtube.com/watch?v=e05wZQMcQwk&t=3447s) | 학습 데이터와 가중치 갱신 범위 |
| [이미지 분류](https://www.youtube.com/watch?v=e05wZQMcQwk&t=3848s) | ViT의 패치와 분류 토큰 |

## 영어 네 자리에서 한국어 다섯 자리로

강의 그림에서 아래쪽 영어 단어, 디코더 아래의 한국어 입력, 디코더 위의 한국어 정답은 서로 다른 줄이다. 학습 때는 아래 표의 세 줄을 모두 준비한다. 번역을 실제로 할 때는 영어 줄과 시작 표시만 주어진다.

| 그림의 줄 | 왼쪽부터 놓이는 내용 | 각 칸의 역할 |
|---|---|---|
| 인코더 입력 | dreams / make / everything / possible | 네 위치 모두 처음부터 읽을 수 있는 원문 |
| 디코더 학습 입력 | BOS / 꿈은 / 무엇이든 / 가능케 / 해 | 해당 위치까지 읽어도 되는 한국어 |
| 디코더 학습 목표 | 꿈은 / 무엇이든 / 가능케 / 해 / EOS | 바로 아래 입력을 읽고 예측해야 하는 다음 토큰 |

BOS는 시퀀스의 시작, EOS는 생성을 끝낸다는 특수 토큰이다. 강의 그림은 문장 끝의 마침표에 EOS를 대응시킨다. 따라서 이 예시에서는 원문 길이 $S=4$, EOS를 포함한 예측 위치 수 $T=5$다. 토큰은 모델이 한 단위로 읽는 항목이며, 여기서는 그림처럼 한 단어를 한 칸으로 센다.

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig07.png]]
*그림 7. 영어 네 단어와 한국어 정답을 서로 다른 어휘에서 읽는 번역 예시 (28:50)*

### 수식에서 세는 대상

| 기호 | 뜻 | 번역 예시에서 읽는 법 |
|---|---|---|
| $x_i$, $z_i$ | 영어 위치 $i$의 입력 벡터와 인코더의 마지막 출력 벡터 | $x_4$는 possible의 입력 표현이고 $z_4$는 나머지 원문까지 참조한 표현이다. |
| $Z$ | $z_i$를 한 행씩 쌓은 원문 행렬 | 행이 네 개다. 디코더는 매번 이 네 행을 읽을 수 있다. |
| $y_t$, $y_{<t}$ | 예측할 한국어 토큰과 그 앞의 토큰들 | $t=3$이면 목표는 ‘가능케’, 앞부분은 ‘꿈은 무엇이든’이다. |
| $d$, $d_k$, $d_v$ | 모델의 벡터 너비, 한 헤드의 key 너비, value 너비 | 문장 길이와 독립적이다. query와 key는 내적을 구하므로 너비가 같다. |
| $V$ | 한국어 어휘의 항목 수 | 한국어의 모든 예측 위치마다 $V$개의 점수가 필요하다. |
| $\theta$ | 학습으로 조정하는 파라미터 전체 | 강의의 목적함수에서 $W$로 묶어 적은 가중치에 해당한다. |

이 글의 행렬은 토큰 한 개를 한 행으로 놓는다. 따라서 길이 $S$의 영어 문장을 인코더에 통과시키면 $Z\in\mathbb R^{S\times d}$다. 인코더 안에서 단어끼리 정보를 주고받아도 네 행은 유지된다. 디코더에 필요한 것은 이 네 위치 중 어떤 정보를 이번 번역 위치에서 읽어 올지 결정하는 연산이다.

## 다음 토큰의 확률과 손실

디코더의 목표는 한 번에 문장 하나의 점수를 직접 출력하는 대신, **지금까지의 번역과 원문이 주어졌을 때 다음 토큰에 줄 확률**을 학습하는 것이다. 이를 $p_\theta(y_t\mid y_{<t},Z)$라고 쓴다. 세로선 왼쪽은 확률을 읽을 목표, 오른쪽은 예측할 때 사용할 수 있는 정보다. 첫 위치에서는 BOS와 원문으로 ‘꿈은’의 확률을 읽고, 둘째 위치에서는 여기에 ‘꿈은’을 더해 ‘무엇이든’의 확률을 읽는다.

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig01.png]]
*그림 1. 디코더가 이전 출력과 인코더의 모든 위치를 조건으로 다음 토큰의 확률을 계산하는 구조 (03:37)*

문장 전체의 확률은 각 단계에서 정답 토큰에 부여한 조건부 확률의 곱이다. 각 항의 조건에 앞부분이 이미 들어 있으므로 단어 사이의 의존 관계도 식에 남는다.

$$
p_\theta(y_1,\ldots,y_T\mid Z)=\prod_{t=1}^{T}p_\theta(y_t\mid y_{<t},Z).
$$

학습은 이 곱을 크게 만드는 방향으로 가중치를 조정한다. 로그는 값의 순서를 보존하고 곱을 합으로 바꾼다. 여기에 음수를 붙이면 확률을 최대화하는 문제가 손실을 최소화하는 문제가 된다. $\log$는 자연로그다.

$$
\mathcal L=-\log p_\theta(y_1,\ldots,y_T\mid Z)
          =-\sum_{t=1}^{T}\log p_\theta(y_t\mid y_{<t},Z).
$$

설명용으로 둘째 자리에서 정답 ‘무엇이든’에 0.8을 주면 그 자리의 손실은 $-\log(0.8)\approx0.223$이다. 같은 정답에 0.2를 주면 $-\log(0.2)\approx1.609$로 커진다. ‘정답 확률을 높인다’와 ‘손실을 줄인다’가 같은 방향임을 이 두 값에서 확인할 수 있다.

## 디코더 블록 안에서 번역 한 자리가 만들어지는 과정

### 첫 연산은 한국어 쪽의 미래를 가린다

디코더 입력은 각 위치의 토큰 임베딩에 위치 정보를 더한 행렬 $H$다. 임베딩은 토큰 번호로 표에서 찾아오는 벡터다. 한 헤드의 self-attention은 이 행렬에서 $Q=HW^Q$, $K=HW^K$, $V_s=HW^V$를 만든다. 각 query는 현재 위치가 찾는 정보, key는 각 위치가 제공하는 비교 단서, value는 실제로 가져올 내용이다. 여기서 $V_s$는 value 행렬이며 어휘 크기 $V$와 구분한다.

$$
s_{ij}=\frac{q_i k_j^\top}{\sqrt{d_k}},\qquad
M_{ij}=\begin{cases}0 & j\le i\\-\infty & j>i\end{cases},
\qquad
\alpha_{ij}=\frac{\exp(s_{ij}+M_{ij})}{\sum_{m=1}^{T}\exp(s_{im}+M_{im})}.
$$

$i$는 읽는 쪽인 query의 행, $j$는 읽힐 수 있는 key의 열이다. 내적 점수를 $\sqrt{d_k}$로 나누어 헤드 너비에 따라 점수 크기가 과도하게 커지는 것을 완화한다. 그다음 causal mask $M$을 더한다. 허용한 칸에는 0을 더해 점수를 유지하고, 미래 칸에는 $-\infty$를 더해 지수값이 0이 되게 한다. 따라서 softmax의 분모에서도 미래 칸은 사라지고 허용된 칸끼리 가중치 합이 1이 된다.

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig02.png]]
*그림 2. 둘째 입력 위치가 두 value에 0.2와 0.8을 주고 나머지 세 위치를 가리는 계산 (08:17)*

그림의 둘째 행은 $a_2=0.2v_1+0.8v_2+0v_3+0v_4+0v_5$다. 이때 둘째 **입력**은 ‘꿈은’이고 둘째 **목표**가 ‘무엇이든’이다. $v_2$를 읽어도 답이 새지 않는 이유는 정답열을 한 칸 옮겼기 때문이다. 아래 표에서 대각선은 자기 입력을 읽는 자리다.

| 예측 목표 | BOS | 꿈은 | 무엇이든 | 가능케 | 해 |
|---|---|---|---|---|---|
| 꿈은 | 읽음 | 가림 | 가림 | 가림 | 가림 |
| 무엇이든 | 읽음 | 읽음 | 가림 | 가림 | 가림 |
| 가능케 | 읽음 | 읽음 | 읽음 | 가림 | 가림 |
| 해 | 읽음 | 읽음 | 읽음 | 읽음 | 가림 |
| EOS | 읽음 | 읽음 | 읽음 | 읽음 | 읽음 |

### 둘째 연산은 한국어 자리에서 영어 원문을 읽는다

cross-attention은 두 시퀀스를 연결한다. 한 디코더 층에서 한국어 쪽의 첫 연산을 마친 행렬을 $H_s$라고 하자. 이 층의 query는 $H_s$에서, key와 value는 영어 인코더의 최종 출력 $Z$에서 만든다. 아래의 세 $W$는 이 층의 cross-attention 전용 가중치다.

$$
Q_c=H_sW_c^Q,\qquad K_c=ZW_c^K,\qquad V_c=ZW_c^V,\qquad
C=\operatorname{softmax}_{\mathrm{row}}\!\left(\frac{Q_cK_c^\top}{\sqrt{d_k}}\right)V_c.
$$

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig03.png]]
*그림 3. 현재 번역문에서 만든 query와 원문에서 만든 key 및 value가 만나는 하위층 (11:18)*

번역 예시에서 $Q_c$는 ${5\times d_k}$, $K_c$는 ${4\times d_k}$다. 전치한 key와 곱하면 점수는 ${5\times4}$가 된다. 행마다 영어 네 위치에 대한 비율을 구하고, ${4\times d_v}$인 $V_c$와 곱하면 한국어 다섯 자리에 맞춰 ${5\times d_v}$의 내용이 돌아온다. ‘가능케’를 예측하는 행이 possible을 강하게 참조할 수 있지만 실제 비율은 모델이 학습한다.

원문은 번역 시작 전에 모두 주어진다. 그러므로 한국어의 미래를 차단하는 삼각 마스크를 원문 네 열에 적용할 이유가 없다. 같은 원문을 계속 번역하는 동안 $Z$와 가중치는 그대로이므로 **각 디코더 층이 자기 $K_c,V_c$를 한 번 계산해 다음 생성 단계에서 재사용**할 수 있다. 다른 원문을 주면 $Z$가 바뀌며, 같은 원문이어도 다른 층은 자기 투영 가중치를 쓴다.

### 여러 헤드를 결합하고 각 행의 성분을 바꾼다

각 attention 하위층은 여러 헤드가 읽은 결과를 옆으로 이어 붙이고 출력 투영으로 너비 $d$를 복원한다. 한 헤드는 ‘가능케’와 possible의 관계에, 다른 헤드는 번역문 앞부분과 원문 전체의 관계에 서로 다른 비중을 줄 수 있다. 특정 헤드의 역할을 미리 지정할 필요는 없다.

그다음 위치별 신경망은 한 행 $h$에 아래 계산을 한다. 첫 행렬이 중간 너비로 성분을 조합하고 ReLU가 양수 성분을 통과시키며 둘째 행렬이 너비 $d$로 되돌린다. 같은 가중치를 모든 행에 쓰므로 이 단계에서는 둘째 행의 계산에 셋째 행을 가져오지 않는다.

$$
\operatorname{FFN}(h)=\operatorname{ReLU}(hW_1+b_1)W_2+b_2.
$$

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig04.png]]
*그림 4. 위치별 신경망과 잔차 연결을 포함한 디코더 블록의 반복 (15:23)*

원래 Transformer 그림에서 각 하위층 $F$의 출력은 $\operatorname{LayerNorm}(h+F(h))$다. 잔차 연결은 들어온 표현을 합으로 전달하고, 정규화는 각 위치의 특징 성분을 기준으로 크기를 조절한다. 강의의 디코더는 ‘마스크를 쓴 self-attention → cross-attention → 위치별 신경망’을 한 블록으로 여섯 번 쌓는다. 토큰 임베딩과 위치 정보는 맨 아래에서 더하며, 위층은 바로 아래 블록의 결과를 입력으로 받는다.

### 출력층은 한 자리마다 한국어 어휘 전체를 채점한다

마지막 블록의 출력 $H_f$는 $T\times d$다. 한 행에는 번역에 필요한 정보가 담겼지만 각 성분에는 아직 ‘꿈은’, ‘무엇이든’ 같은 어휘 이름이 붙어 있지 않다. 출력 행렬 $W_o\in\mathbb R^{d\times V}$로 각 행을 어휘당 점수 하나씩으로 바꾼다. 이 정규화 전 점수가 로짓이다.

$$
L=H_f W_o+b_o,\qquad
p_{t,j}=\frac{\exp L_{t,j}}{\sum_{k=1}^{V}\exp L_{t,k}}.
$$

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig05.png]]
*그림 5. 마지막 디코더 블록 위에 놓인 어휘 투영과 softmax (19:08)*

입력이 다섯 행이라면 결과도 다섯 행이다. 바뀐 것은 **행당 성분 수**다. 예를 들어 $d=512$, 한국어 어휘가 8,000개라면 ${5\times512}$가 ${5\times8{,}000}$이 된다. 어휘 개수는 강의의 설명용 설정이며, 생성할 문장의 길이는 매 단계 어떤 토큰을 선택하고 언제 EOS를 만나는지에 따라 정해진다.

한국어 입력 임베딩 표 $E$의 크기는 $V\times d$다. 토큰 번호로 행 하나를 찾아오던 이 표를 전치하면 $E^\top$가 정확히 $d\times V$가 된다. **Weight tying**은 $W_o=E^\top$로 두어 같은 파라미터를 양쪽에 사용하는 선택이다. 그러면 토큰 $j$의 로짓은 마지막 표현과 $E$의 $j$번째 행의 내적에 편향을 더한 값이다. 같은 표로도 다음 토큰을 고를 수 있는 이유는 마지막 표현이 이미 원문과 앞선 번역을 반영하기 때문이다.

## 학습 한 번과 번역 한 번의 차이

### 정답이 있는 학습

teacher forcing은 모델이 직전에 했을 선택 대신 데이터에 기록된 직전 정답을 입력으로 사용하는 방식이다. 따라서 학습 시점에는 다섯 입력 행을 미리 만들 수 있다. 한 번의 순전파에서 다섯 행의 점수를 계산하고 앞서 본 삼각 마스크로 각 행에 허용된 정보만 남긴다. 이것이 위치들을 병렬로 계산하면서도 자기회귀 조건을 지키는 방법이다.

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig08.png]]
*그림 8. 한 칸 이동한 입력 위에서 다섯 위치의 예측 분포와 정답을 짝짓는 학습 (32:39)*

그림에서 초록색 $\hat y_t$는 한국어 어휘 전체의 확률 분포이고 그 위의 $y_t$는 정답이다. 정답을 원핫 벡터 $g_t$로 쓰면 정답 번호 $j^\star$의 성분만 1이고 나머지는 0이다. 그러므로 교차 엔트로피에서 위치 $t$의 손실은 아래처럼 한 항으로 줄어든다.

$$
\ell_t=-\sum_{j=1}^{V}g_{t,j}\log p_{t,j}=-\log p_{t,j^\star}.
$$

이것이 앞서 조건부 확률의 곱에서 얻은 음의 로그와 같은 값이다. 강의는 다섯 손실을 합해 역전파한다. 예컨대 셋째 목표 ‘가능케’에 낮은 확률을 주었다면 그 오차는 출력 투영과 디코더뿐 아니라 cross-attention을 거쳐 원문을 만든 인코더에도 전달된다. 학습 대상으로 둔 임베딩 표도 함께 갱신한다.

### 정답이 없는 추론

번역할 때 영어 네 단어는 여전히 처음부터 주어져 있다. 인코더는 한 번만 실행한다. 디코더는 BOS로 첫 분포를 구한 뒤 그 분포에서 토큰 하나를 고른다. 그림에서 ‘분포’와 ‘선택한 토큰’은 별도 칸이다. 다음 입력이 되는 것은 **선택한 토큰 번호로 찾은 임베딩**이다.

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig09.png]]
*그림 9. 시작 토큰에서 얻은 첫 확률 분포와 첫 번째 선택 (35:15)*

| 생성 단계 | 그때까지 디코더에 주어진 것 | 이번에 얻는 것 |
|---|---|---|
| 1 | 영어 원문의 표현과 BOS | 첫 분포에서 ‘꿈은’ 선택 |
| 2 | 같은 원문의 표현과 BOS, 꿈은 | 두 번째 분포에서 ‘무엇이든’ 선택 |
| 3 | 같은 원문의 표현과 BOS, 꿈은, 무엇이든 | 세 번째 분포에서 ‘가능케’ 선택 |
| 종료 | 앞에서 선택한 토큰 전부 | EOS를 선택하면 멈춘다. 설정한 최대 길이에 도달해도 멈춘다. |

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig10.png]]
*그림 10. 선택한 한국어 토큰을 입력으로 되돌려 종료 토큰까지 번역하는 과정 (37:08)*

학습 때 다섯 줄로 펼쳐 놓았던 의존 관계가 여기서는 실제 실행 순서가 된다. 첫 선택이 달라지면 둘째 분포의 조건부터 달라진다. 그래서 같은 모델이라도 후보를 고르는 규칙에 따라 완성된 번역이 달라질 수 있다.

### 빔 탐색에서 첫 단어의 순위가 뒤집히는 예

greedy 디코딩은 매 단계 확률이 가장 큰 토큰 하나를 고른다. 강의 예시에서 첫 분포는 ‘나는’이 0.5, ‘너는’이 0.3이다. greedy는 ‘나는’을 고르고 그 뒤에서 가장 유력한 ‘밥을’을 고른다. 빔 탐색은 폭 $k=2$로 두 접두부를 모두 유지하고 깊이 두 단계까지 확장한다.

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig06.png]]
*그림 6. 첫 단어 후보 두 개에서 뻗은 네 경로의 누적 확률 비교 (25:43)*

| 첫 토큰 | 다음 토큰 | 접두부의 누적 확률 |
|---|---|---|
| 나는 (0.5) | 밥을 (0.4) | 0.5 × 0.4 = 0.20 |
| 나는 (0.5) | 죽을 (0.3) | 0.5 × 0.3 = 0.15 |
| 너는 (0.3) | 라면을 (0.7) | 0.3 × 0.7 = **0.21** |
| 너는 (0.3) | 밥을 (0.2) | 0.3 × 0.2 = 0.06 |

둘째 열의 확률은 첫 토큰이 이미 선택되었다는 조건 아래의 값이다. ‘라면을’의 0.7에 첫 단계의 0.3을 곱해야 두 단어 경로의 점수가 된다. 폭 2를 유지하면 ‘너는 라면을’과 ‘나는 밥을’이 남는다. 이 예시는 길이가 같은 후보의 비교이며, 빔 밖으로 탈락한 경로까지 탐색한 결과는 아니다.

긴 문장에서는 작은 확률을 계속 곱하면 수치가 0에 가까워진다. 대신 이전 누적 점수에 이번 토큰의 로그 확률을 더한다. 로그가 순서를 보존하므로 두 단어 예시에서도 $\log(0.3)+\log(0.7)>\log(0.5)+\log(0.4)$다. 학습에서 로그를 취한 이유와 같은 성질을 디코딩에서도 이용한다.

## 같은 번역을 디코더만으로 수행하는 방법

인코더와 디코더를 나눈 구조에서 영어 정보는 $Z$를 거쳐 cross-attention으로 들어왔다. 디코더 전용 구조에서는 영어 토큰을 한국어보다 먼저 같은 시퀀스에 배치한다. 이제 한국어 위치에서 왼쪽을 읽기만 해도 영어 원문이 보인다. 별도 인코더에서 건너오는 연결이 사라지고, 마스크를 쓴 self-attention과 위치별 신경망이 남는다.

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig11.png]]
*그림 11. 인코더와 교차 연결을 제거한 디코더 전용 구조 (38:43)*

학습 그림의 입력은 ‘dreams / make / everything / possible / BOS / 꿈은 / 무엇이든 / 가능케 / 해’다. 예컨대 BOS 자리에서 첫 한국어 정답을 예측할 때는 왼쪽의 영어 네 자리와 BOS까지 볼 수 있다. ‘무엇이든’ 자리에서는 영어와 BOS, ‘꿈은 무엇이든’까지 볼 수 있다. 강의의 **번역 학습 예시**는 번역하는 위치의 분포를 목표와 비교한다.

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig12.png]]
*그림 12. 원문과 정답을 잇고 번역 위치의 손실을 구하는 디코더 전용 학습 (41:42)*

추론에서는 영어 접두부와 BOS를 먼저 처리한다. 마지막 자리에서 고른 ‘꿈은’을 오른쪽에 추가하면 그 자리의 출력으로 다음 단어를 고를 수 있다. 영어와 이미 생성한 한국어가 한 줄에서 함께 참조되는 점이 인코더와 디코더를 나눈 그림과 다르다.

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig13.png]]
*그림 13. 영어 접두부 뒤에 한국어 토큰을 이어 쓰는 디코더 전용 추론 (43:29)*

| 구조 | 한 query가 읽는 곳 | 대표적으로 읽어 쓰는 출력 |
|---|---|---|
| 인코더 전용 | 입력 양쪽의 유효 토큰 | 빈칸 위치의 표현 또는 문장 분류용 표현 |
| 인코더와 디코더 | 번역문 앞부분은 self-attention, 영어 전체는 cross-attention으로 참조 | 한국어 어휘에 대한 다음 토큰 분포 |
| 디코더 전용 | 하나로 이은 시퀀스에서 현재와 그 왼쪽 | 접두부 다음에 올 토큰 분포 |

## 언어 모델에서 달라지는 입력과 정답

### 다음 단어 예측과 빈칸 복원

강의는 ‘나보기가 역겨워 가실 때에는’이라는 시구로 GPT와 BERT를 비교한다. GPT는 왼쪽에서 ‘가실’까지 주면 다음 단어 ‘때에는’에 확률을 배정한다. BERT의 빈칸 복원에서는 목표 자리를 가리고 그 앞뒤 단어를 함께 준다. 따라서 BERT가 오른쪽 문맥을 쓰는 것은 문제 정의와 일치한다.

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig14.png]]
*그림 14. 같은 시구에서 다음 단어를 예측하는 GPT와 가린 단어를 복원하는 BERT (45:30)*

GPT 방식에서 마지막 위치의 로짓 $l_j$를 얻은 뒤에는 **온도** $\tau>0$로 분포의 집중도를 조정할 수 있다. 온도가 1이면 원래 softmax다.

$$
p_j(\tau)=\frac{\exp(l_j/\tau)}{\sum_k\exp(l_k/\tau)},\qquad
\frac{p_a(\tau)}{p_b(\tau)}=\exp\!\left(\frac{l_a-l_b}{\tau}\right).
$$

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig15.png]]
*그림 15. 어휘 점수를 온도로 나눈 뒤 확률 분포를 구하는 디코딩 식 (46:59)*

예를 들어 두 후보의 로짓 차이가 1이면 온도 1에서 둘의 확률비는 약 2.72다. 온도를 0.5로 낮추면 약 7.39, 2로 높이면 약 1.65가 된다. 온도는 후보의 순위는 유지하면서 뽑힐 확률의 격차를 바꾼다. 따라서 매번 최댓값만 고르면 온도를 바꿔도 1위는 같고, 분포에서 샘플링하면 다양한 후보가 나올 빈도가 달라진다. 1위가 실제 정답인지는 별도의 문제다.

### BERT가 두 문장을 입력받는 법

BERT는 두 문장을 ‘[CLS] A [SEP] B [SEP]’ 순으로 이어 받는다. [SEP]는 경계를 표시하고, [CLS]는 두 문장이 어떤 관계인지 분류할 때 읽을 위치를 마련한다. [CLS]도 인코더 안에서 다른 위치를 참조해 문맥 정보를 모은다.

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig16.png]]
*그림 16. 두 문장의 토큰과 문장 구분 및 위치 임베딩을 더하는 BERT 입력 (50:40)*

한 위치의 입력은 $h_i=e_{\mathrm{token}(i)}+e_{\mathrm{position}(i)}+e_{\mathrm{segment}(i)}$다. 첫 항은 무슨 토큰인지, 둘째는 전체 시퀀스에서 몇 번째인지, 셋째는 A와 B 중 어느 문장에 속하는지를 나타낸다. 세 벡터는 같은 너비라 성분별로 더할 수 있다. 예를 들어 A와 B에 같은 단어가 한 번씩 나오면 토큰 벡터는 같아도 위치와 문장 구분 벡터가 달라진다.

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig17.png]]
*그림 17. 선택한 위치의 입력을 세 방식으로 바꾸고 원래 단어를 예측하는 학습 (52:22)*

BERT의 첫 과제는 선택한 위치의 원래 토큰을 복원하는 것이다. 전체 위치의 15%를 고른 뒤 **고른 위치 안에서** 80%는 [MASK], 10%는 무작위 토큰, 10%는 원래 토큰 그대로 둔다. 예를 들어 대상이 1,000자리라면 기대 개수는 선택 150자리, 그중 각각 120, 15, 15자리다. 손실을 계산할 때는 세 그룹 모두 처음의 정답 토큰을 사용한다.

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig18.png]]
*그림 18. 분류 토큰으로 두 번째 문장이 첫 문장 다음에 오는지 예측하는 과제 (53:35)*

두 번째 과제는 두 문장이 원래 이어졌는지 [CLS]의 출력으로 분류하는 것이다. **학습 쌍 전체의 50%**는 실제로 이어지는 두 문장이고, 나머지 50%는 임의로 고른 두 번째 문장을 붙인 예다. 강의는 후속 모델 중 이 과제를 생략한 예로 RoBERTa를 든다.

### GPT-3의 숫자를 구조도에 대입하기

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig19.png]]
*그림 19. GPT-3의 문맥 길이와 모델 너비, 헤드 수, 학습 토큰 수 (55:10)*

| 강의의 GPT-3 설정 | 구조에서 뜻하는 것 |
|---|---|
| 최대 2,048토큰 | 한 입력 시퀀스에서 처리하는 위치 수의 한도 |
| 모델 너비 12,288, 헤드 96개 | 너비를 나누면 한 헤드가 128성분을 사용한다. |
| 디코더 블록 96층 | 한 층의 결과를 다음 층으로 96층에 걸쳐 전달한다. |
| 파라미터 1,750억 개, 학습 토큰 약 3,000억 개 | 앞의 수는 모델에 저장되는 학습값의 개수이고 뒤의 수는 훈련 중 처리한 토큰 수다. |

층 수와 헤드 수는 이 모델에서 우연히 값이 같다. 헤드는 한 층 안에서 동시에 다른 관계를 읽고, 층은 그 결과를 다음 변환의 입력으로 쓴다. 강의는 GPT-3 뒤의 응용으로 코드 생성과 이미지 생성을 간략히 소개한 뒤, 이미 학습한 모델을 새 과제에 맞추는 방법으로 넘어간다.

## 학습된 모델을 새 과제에 맞추는 방법

### 학습 신호와 갱신할 가중치

새 번역 예시처럼 입력과 모범 답변이 짝을 이루면 지도 데이터로 학습할 수 있다. 한편 같은 질문에 대한 답변 A, B, C, D의 선호 순위만 받을 수도 있다. 이때 무엇을 학습 신호로 삼는지와 어떤 파라미터를 바꿀지는 별개의 선택이다.

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig20.png]]
*그림 20. 지도 데이터와 선호 데이터를 사용하는 학습 절차 및 갱신 범위 비교 (01:00:44)*

| 강의에서 소개한 방법 | 학습에 사용하는 정보와 바뀌는 값 |
|---|---|
| 지도 fine-tuning | 모범 답변의 토큰에 높은 확률을 주도록 학습한다. 강의의 전체 갱신 예시는 모델 전체를 조정하며, 소량의 새 데이터로 기존 능력이 크게 바뀌는 것을 줄이기 위해 작은 학습률을 쓴다. |
| PEFT | 조정할 파라미터의 수를 제한한다. 지도 데이터를 사용하면서도 기존 가중치를 동결하고 새로 추가한 파라미터만 학습할 수 있다. |
| 사람의 선호를 이용한 강화학습 | 강의의 RLHF 절차는 여러 답변에 대한 선호를 수집하고, 선호를 예측하는 보상 모델을 학습한 다음, 그 점수를 이용해 답변을 생성하는 모델을 조정한다. |

### LoRA의 두 행렬이 원래 가중치와 만나는 곳

LoRA는 기존 가중치를 동결하고 그 가중치에 **더할 변화량**을 학습한다. 강의의 정사각형 가중치 $W$를 예로 들면 전체 변화량의 크기는 $d\times d$다. 여기에 직접 $d^2$개의 변수를 두는 대신, 작은 중간 너비 $r$을 거치는 두 행렬의 곱으로 표현한다.

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig21.png]]
*그림 21. 동결한 가중치 옆에서 작은 두 행렬의 곱으로 변화를 학습하는 LoRA (01:02:37)*

강의 화면의 열벡터식 $W+sBA$와 같은 계산을 이 글의 행벡터 관례로 쓰면 아래와 같다. $A_r\in\mathbb R^{d\times r}$가 입력을 좁히고 $B_r\in\mathbb R^{r\times d}$가 다시 넓힌다. $s$는 변화량의 크기를 조절하는 상수다.

$$
h=xW+s(xA_r)B_r=x(W+sA_rB_r).
$$

두 경로의 출력은 모두 폭 $d$여서 더할 수 있다. 예를 들어 $d=512$, $r=8$이면 원래 행렬에는 262,144개 값이 있고, 새로 학습할 두 행렬에는 합계 8,192개가 있다. 이는 해당 행렬 하나의 크기 대비 3.125%다. 두 작은 행렬의 곱은 랭크가 최대 $r$이므로 학습할 변화의 범위도 제한된다.

강의는 query와 value 투영을 적용 위치의 예로 든다. 어느 투영을 조정할지는 설정에 따라 달라진다. 학습이 끝나면 식의 오른쪽처럼 변화량을 원래 가중치에 미리 더해 하나의 행렬곱으로 추론할 수 있다.

### 어댑터가 잔차 경로를 두는 이유

어댑터는 블록 안에 작은 신경망을 추가한다. 입력을 좁혔다가 비선형 변환을 거쳐 다시 넓힌 뒤 원래 입력과 더한다. 학습하는 부분을 $f$라 하면 출력은 $h+f(h)$다. $f(h)$가 작은 입력에서는 원래 표현이 거의 그대로 지나간다. 경로가 있다는 사실만으로 학습 효과의 크기를 판단할 수는 없고, 실제로 더해진 값이 얼마나 되는지를 보아야 한다.

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig22.png]]
*그림 22. 어댑터 내부의 축소와 확장 투영을 건너뛰는 잔차 경로 (01:03:48)*

LoRA의 추가 경로는 두 선형 행렬의 곱이어서 기존 가중치와 합칠 수 있다. 강의에서 소개한 어댑터는 내부에 비선형 변환이 있어 일반적으로 추론 때도 블록에 남는다. 두 방법 모두 기존 가중치를 보존하면서 학습할 값의 수를 줄인다.

## 이미지 패치가 인코더의 입력이 되는 과정

### 픽셀 수, 패치 수, 벡터 너비

ViT는 이미지를 일정한 크기의 패치로 나누고 **패치 하나를 토큰 하나**로 취급한다. 강의 그림의 번호는 패치를 펼쳐 투영하는 단계, 분류 토큰을 추가하는 단계, 위치 정보를 더하는 단계를 구별한다. 패치 임베딩에는 해당 조각의 픽셀 내용이 들어가고, 위치 임베딩에는 그 조각이 놓였던 자리가 담긴다.

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig23.png]]
*그림 23. 이미지 패치를 벡터로 투영하고 분류 토큰의 출력으로 클래스를 예측하는 ViT (01:10:56)*

높이 $H$, 너비 $W$, 채널 수 $C$인 이미지를 한 변이 $P$인 정사각형으로 겹치지 않게 나누자. 두 변이 $P$의 배수라면 패치 수는 $N=(H/P)(W/P)$이고, 한 패치를 펼친 행벡터 $u_i$의 성분 수는 $P^2C$다. 패치마다 같은 행렬 $E_p\in\mathbb R^{P^2C\times d}$를 곱하면 서로 다른 픽셀 조각이 모두 모델 너비 $d$로 바뀐다.

| 변환 | 224 × 224 RGB 이미지와 16 × 16픽셀 패치의 예 |
|---|---|
| 이미지 분할 | 가로 14개, 세로 14개이므로 패치는 196개 |
| 패치 하나 펼치기 | 16 × 16 × 3 = 768성분 |
| 패치마다 투영 | 196 × 768에 768 × $d$를 곱해 196 × $d$ |
| 분류 토큰 추가와 위치 벡터 덧셈 | [CLS]를 맨 앞에 붙여 197 × $d$로 만들고, 같은 크기의 위치 벡터 표를 더한다. |
| 인코더와 분류기 | 마지막에도 197행이다. 맨 앞의 한 행을 분류기에 보내 사진 전체의 클래스 점수를 낸다. |

강의에서 말한 ‘257개 출력’은 가로와 세로에 **패치가 각각 16개**인 다른 계산이다. 예를 들어 256 × 256 이미지를 16 × 16픽셀로 나누면 256개 패치와 [CLS] 한 개가 된다. 그림의 ‘14 × 14 tokens’처럼 격자에서 센 수와 ‘16 × 16 pixels’처럼 패치 하나에서 센 수는 단위부터 다르다.

인코더에서는 [CLS]도 다른 패치 위치를 읽는다. 여러 층을 통과하면 맨 앞 행은 이미지 전체를 참조한 표현이 된다. 분류할 클래스가 1,000개라면 분류기가 이 한 행을 1,000개 점수로 바꾼다. 번역 디코더가 각 한국어 위치에서 어휘 전체를 채점한 것과 달리, 여기서 판정할 대상은 사진 한 장이다.

### 정확도 표와 연산량을 함께 읽는 법

강의 화면에서 Ours-JFT와 Ours-I21k는 ViT가 미리 학습한 데이터 조건이다. 모델 크기까지 함께 바뀌는 열들이 있으므로, 데이터 조건을 비교할 때는 같은 ViT-L/16끼리 먼저 읽는 편이 정확하다.

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig24.png]]
*그림 24. 두 학습 데이터 조건에서의 ViT 정확도와 TPU 사용량 (01:12:50)*

| 비교 대상 | ImageNet 정확도 | 모델과 학습 조건 |
|---|---|---|
| ViT-L/16, ImageNet-21K 학습 | 85.30% | 같은 모델이 JFT로 학습했을 때와 비교할 출발점 |
| ViT-L/16, JFT 학습 | 87.76% | 위 조건보다 2.46%p 높다. |
| ViT-H/14, JFT 학습 | 88.55% | 모델과 패치 크기도 달라진 조건이다. |
| BiT-L, ResNet152x4 | 87.54% | 화면이 인용한 합성곱 신경망 비교값이다. |

ViT-H/14 열의 2,500 TPUv3 코어일은 60,000코어시간이다. 80코어를 계속 쓴다고 가정하면 750시간, 약 31일에 해당한다. 화면의 비용 추정은 코어시간당 1.20달러를 적용한 약 72,000달러와 0.51달러를 적용한 약 30,600달러다. 이는 표에 든 단가로 연산량을 환산한 강의 예시다.

![[assets/fairlab-2026-physical-ai-lecture-6-transformer-2/fig25.png]]
*그림 25. 멀리 떨어진 이미지 패치 사이의 관계를 설명하는 예시 (01:16:13)*

합성곱은 작은 주변 영역의 특징을 먼저 결합하고 층을 거치면서 더 넓은 영역을 본다. ViT의 전체 self-attention에서는 첫 층부터 멀리 떨어진 두 패치가 서로를 참조할 수 있다. 강의는 이 차이를 먼 위치 사이의 관계를 학습하는 데 유리할 수 있는 이유로 든다. 성능 표에서는 이런 구조적 차이와 함께 학습 데이터 규모, 모델 크기, 계산량이 달라졌다는 점도 읽어야 한다.

## 핵심 용어

| 용어 | 그림이나 계산에서 확인할 점 |
|---|---|
| teacher forcing | 둘째 입력 칸에 첫 정답 ‘꿈은’을 놓아 한 번에 여러 위치를 학습한다. |
| causal mask | 둘째 입력은 첫째와 둘째 value까지 읽으며 그 오른쪽의 가중치는 0이다. |
| cross-attention | 번역의 query 행 수와 원문의 key 열 수가 달라질 수 있다. |
| weight tying | 같은 표를 입력에서는 행 조회에, 출력에서는 전치한 어휘 투영에 쓴다. |
| beam width | 한 단계 뒤에도 살아 있는 접두부의 수다. 강의 예시에서는 2개다. |
| patch embedding | 이미지 조각의 픽셀을 투영한 벡터이며 입력을 구성할 때 위치 벡터와 더한다. |

## 관련 페이지

- 영어 네 위치의 벡터가 만들어지는 과정은 앞 강의의 인코더 해설에서 이어 읽을 수 있다. [[llms/fairlab-2026-physical-ai-lecture-5-transformer-1|피지컬AI 5강]]
- 원문과 생성 토큰 사이에 허용된 연결을 그래프로 살펴보는 강연이다. [[llms/perfology-clips-2026-andrej-karpathy-the-future-of|그래프로 보는 Transformer]]
