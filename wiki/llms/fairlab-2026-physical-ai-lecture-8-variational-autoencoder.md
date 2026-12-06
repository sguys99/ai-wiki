---
title: "[피지컬AI 8강] 변분 오토인코더 (VAE)"
type: video
year: 2026
category: llms
channel: "최용훈의 AI 강의실"
url: "https://www.youtube.com/watch?v=P8Cmi6mC5p8"
duration: PT1H12M
raw_path: raw/videos/fairlab-2026-physical-ai-lecture-8-variational-autoencoder.md
raw_filename: fairlab-2026-physical-ai-lecture-8-variational-autoencoder.md
source_collection: external
tags: [vae, generative-model, variational-inference, elbo, conditional-vae]
source: fairlab-2026-physical-ai-lecture-8-variational-autoencoder.md
figures:
  - id: fig01
    label: "Frame 05:26"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig01.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-8-variational-autoencoder-figures/fig01.png
    timestamp: "05:26"
    strategy: keyframe
    caption: "얼굴 사진으로 모델 분포를 추정한 뒤 그 분포에서 새 얼굴을 뽑는 두 단계"
    curated: true
  - id: fig02
    label: "Frame 07:58"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig02.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-8-variational-autoencoder-figures/fig02.png
    timestamp: "07:58"
    strategy: keyframe
    caption: "손글씨 한 장을 네 픽셀의 결합확률로 쓰고 숫자 모양이 모이는 영역을 봉우리로 나타낸 그림"
    curated: true
  - id: fig03
    label: "Frame 12:44"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig03.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-8-variational-autoencoder-figures/fig03.png
    timestamp: "12:44"
    strategy: keyframe
    caption: "밀도를 다루는 방법과 표본을 만드는 방법에 따라 생성 모델을 배치한 강의 분류표"
    curated: true
  - id: fig04
    label: "Frame 15:52"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig04.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-8-variational-autoencoder-figures/fig04.png
    timestamp: "15:52"
    strategy: keyframe
    caption: "원본과 복원본 사이에 좁은 벡터를 두고 같은 위치의 픽셀을 비교하는 구조"
    curated: true
  - id: fig05
    label: "Frame 20:22"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig05.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-8-variational-autoencoder-figures/fig05.png
    timestamp: "20:22"
    strategy: keyframe
    caption: "깨끗한 입력에 잡음을 섞는 단계와 깨끗한 원본을 복원 목표로 쓰는 경로"
    curated: true
  - id: fig06
    label: "Frame 25:24"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig06.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-8-variational-autoencoder-figures/fig06.png
    timestamp: "25:24"
    strategy: keyframe
    caption: "한 점에 부호화하는 AE와 분포에서 벡터를 뽑는 VAE의 비교"
    curated: true
  - id: fig07
    label: "Frame 32:20"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig07.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-8-variational-autoencoder-figures/fig07.png
    timestamp: "32:20"
    strategy: keyframe
    caption: "베이즈 규칙에서 조건의 방향을 바꾸는 식과 사건을 네 조각으로 나눈 주변화 도식"
    curated: true
  - id: fig08
    label: "Frame 36:58"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig08.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-8-variational-autoencoder-figures/fig08.png
    timestamp: "36:58"
    strategy: keyframe
    caption: "정확한 사후분포의 분모에 남는 적분과 이를 우회하는 인코더"
    curated: true
  - id: fig09
    label: "Frame 40:19"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig09.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-8-variational-autoencoder-figures/fig09.png
    timestamp: "40:19"
    strategy: keyframe
    caption: "입력에 따라 달라지는 정규분포와 생성 때 사용하는 고정 표준정규분포"
    curated: true
  - id: fig10
    label: "Frame 43:09"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig10.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-8-variational-autoencoder-figures/fig10.png
    timestamp: "43:09"
    strategy: keyframe
    caption: "인코더의 평균과 표준편차에 독립 잡음을 결합해 디코더로 보내는 계산 경로"
    curated: true
  - id: fig11
    label: "Frame 45:29"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig11.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-8-variational-autoencoder-figures/fig11.png
    timestamp: "45:29"
    strategy: keyframe
    caption: "입출력 이미지를 잇는 재구성 항과 두 분포를 비교하는 정규화 항"
    curated: true
  - id: fig12
    label: "Frame 49:58"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig12.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-8-variational-autoencoder-figures/fig12.png
    timestamp: "49:58"
    strategy: keyframe
    caption: "로그 안의 곱을 세 항으로 분리하고 사후분포와의 KL 항을 분리하는 유도"
    curated: true
  - id: fig13
    label: "Frame 53:35"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig13.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-8-variational-autoencoder-figures/fig13.png
    timestamp: "53:35"
    strategy: keyframe
    caption: "이산 합과 연속 적분으로 쓴 KL divergence의 정의 및 순서를 바꾸었을 때의 비대칭성"
    curated: true
  - id: fig14
    label: "Frame 57:16"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig14.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-8-variational-autoencoder-figures/fig14.png
    timestamp: "57:16"
    strategy: keyframe
    caption: "한 이미지의 재구성 기댓값을 추정하는 식과 좌표별 가우시안 KL 계산식"
    curated: true
  - id: fig15
    label: "Frame 58:50"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig15.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-8-variational-autoencoder-figures/fig15.png
    timestamp: "58:50"
    strategy: keyframe
    caption: "표준정규분포에서 디코더로 이어지는 생성 경로와 사후분포 붕괴 조건"
    curated: true
  - id: fig16
    label: "Frame 01:03:40"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig16.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-8-variational-autoencoder-figures/fig16.png
    timestamp: "01:03:40"
    strategy: keyframe
    caption: "얼굴 격자의 가로 방향 시선 변화와 세로 방향 미소 변화, 오른쪽의 속성 조절 예시"
    curated: true
  - id: fig17
    label: "Frame 01:05:25"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig17.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-8-variational-autoencoder-figures/fig17.png
    timestamp: "01:05:25"
    strategy: keyframe
    caption: "2차원 손글씨 표현을 복호화하는 MNIST 실습과 숫자 모양이 바뀌는 격자"
    curated: true
  - id: fig18
    label: "Frame 01:07:53"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig18.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-8-variational-autoencoder-figures/fig18.png
    timestamp: "01:07:53"
    strategy: keyframe
    caption: "숫자 레이블을 인코더와 디코더에 함께 전달하는 조건부 생성 구조"
    curated: true
  - id: fig19
    label: "Frame 01:09:49"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig19.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-8-variational-autoencoder-figures/fig19.png
    timestamp: "01:09:49"
    strategy: keyframe
    caption: "레이블 3을 고정하고 서로 다른 세 벡터에서 생성한 손글씨"
    curated: true
---

## 요약

손으로 쓴 숫자 3 한 장을 작은 벡터로 압축하면 그 벡터로 원본을 다시 그릴 수 있다. 그런데 원본을 치우고 처음 보는 필체의 3을 그리려면 다른 문제가 생긴다. 새 손글씨에 해당하는 벡터를 어디서 뽑아야 하는지 알아야 한다.

변분 autoencoder(VAE)는 두 가지를 함께 배운다. **인코더**는 손글씨 한 장을 보고 그 이미지를 설명할 만한 벡터들의 분포를 정한다. **디코더**는 거기서 뽑은 벡터로 원본을 복원한다. 학습하는 동안 인코더의 분포를 미리 정한 표준정규분포에 가깝게 유지하면, 생성할 때는 원본 없이도 표준정규분포에서 벡터를 뽑아 디코더에 줄 수 있다. 원하는 숫자가 3이라는 조건까지 전달하는 방법은 마지막 절의 조건부 VAE에서 다룬다.

| 다시 볼 구간 | 강의 화면에서 확인할 내용 |
|---|---|
| [05:26 데이터와 생성](https://www.youtube.com/watch?v=P8Cmi6mC5p8&t=326s) | 실제 사진에서 분포를 추정하는 화살표와 새 사진을 만드는 화살표 |
| [15:52 압축과 복원](https://www.youtube.com/watch?v=P8Cmi6mC5p8&t=952s) | 두 신경망 사이의 작은 벡터와 픽셀별 손실 |
| [32:20 베이즈 규칙](https://www.youtube.com/watch?v=P8Cmi6mC5p8&t=1940s) | 조건의 방향, 네 영역의 합, 분모에 남는 적분 |
| [43:09 표본 추출](https://www.youtube.com/watch?v=P8Cmi6mC5p8&t=2589s) | 잡음과 인코더 출력이 만나는 곱셈과 덧셈 |
| [49:58 ELBO 유도](https://www.youtube.com/watch?v=P8Cmi6mC5p8&t=2998s) | 색으로 구분한 세 항과 그중 두 항으로 만든 하한 |
| [57:16 실제 손실](https://www.youtube.com/watch?v=P8Cmi6mC5p8&t=3436s) | 베르누이 재구성 항의 픽셀 합과 가우시안 KL의 좌표 합 |
| [1:09:49 조건부 생성](https://www.youtube.com/watch?v=P8Cmi6mC5p8&t=4189s) | 같은 레이블에서 나온 서로 다른 손글씨 |

## 생성 모델이 배우는 분포

세상에 있을 법한 얼굴 사진 전체의 분포를 $p(x)$라고 하자. 여기서 $x$는 사진 한 장이다. 학습할 때 손에 있는 것은 사진 $N$장이다. 각 사진에 $\frac{1}{N}$씩 무게를 주면 수집한 표본의 경험분포 $p_{\mathrm{data}}$를 얻는다. 이 표본이 모집단을 잘 대표할수록 경험분포는 실제 얼굴의 특징을 더 잘 반영한다.

모델 분포 $p_\theta(x)$의 아래첨자 $\theta$는 학습으로 조정할 신경망의 파라미터다. 사진으로 $\theta$를 추정하는 과정이 학습이고, 학습한 모델에서 새로운 $x$를 뽑는 과정이 생성이다. 그림의 왼쪽과 오른쪽에는 모두 얼굴이 있지만, 왼쪽 사진은 학습에 쓰인 표본이고 오른쪽 사진은 모델의 출력이다.

![[assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig01.png]]
*Figure 1: 얼굴 사진으로 모델 분포를 추정한 뒤 그 분포에서 새 얼굴을 뽑는 두 단계 (05:26)*

### 픽셀 네 개로 보는 결합확률

강의는 학습용과 시험용을 합쳐 7만 장인 MNIST 손글씨를 예로 든다. 계산의 의미를 보려고 이미지를 2×2 흑백 격자로 줄이면 왼쪽 위 픽셀 하나를 읽는 일과 네 픽셀이 함께 특정한 손글씨를 이루는 일의 차이가 보인다.

$$
p(x)=p(x_{11},x_{12},x_{21},x_{22}).
$$

강의 화면에서 네 밝기는 순서대로 0, 255, 27, 57이다. 8비트 밝기 네 개에는 ${256}^4$가지 배열이 가능하다. 이 수는 가능한 배열의 개수다. 각 배열이 실제 손글씨에서 같은 빈도로 나타난다는 뜻은 아니다. 한 픽셀이 어두우면 바로 옆 픽셀도 같은 획에 속할 가능성이 있다. 네 픽셀의 개별 확률을 그대로 곱하면 이런 관계를 잃는다.

![[assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig02.png]]
*Figure 2: 손글씨 한 장을 네 픽셀의 결합확률로 쓰고 숫자 모양이 모이는 영역을 봉우리로 나타낸 그림 (07:58)*

봉우리 그림은 손글씨처럼 보이는 배열이 모여 있는 영역을 단순화한 것이다. 숫자 8의 한 픽셀 밝기를 조금 바꾸어도 여전히 8로 읽힌다. 학습한 분포가 그 주변에도 무게를 주면 훈련 사진과 조금 다른 8을 뽑을 수 있다. 그림의 봉우리 열 개는 이 직관을 보여 주는 예시이며, MNIST에서 실제로 측정한 밀도 곡선은 아니다.

### 생성 모델 분류에서 VAE의 위치

강의의 분류표는 모델이 특정 입력에 부여한 밀도를 계산하는 문제와 표본을 생성하는 문제를 나누어 본다. 명시적 모델이라도 배운 분포가 실제 분포와 정확히 같다는 보장은 없다. 여기서 ‘정확히 계산한다’는 말은 **주어진 모델 안에서 그 모델의 밀도를 평가하는 연산**에 관한 말이다.

![[assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig03.png]]
*Figure 3: 밀도를 다루는 방법과 표본을 만드는 방법에 따라 생성 모델을 배치한 강의 분류표 (12:44)*

| 화면 속 경로 | 예 | 강의에서 주목할 차이 |
|---|---|---|
| 밀도를 직접 계산 | 자기회귀 모델, normalizing flow | 모델이 특정 입력에 주는 밀도를 계산할 수 있다 |
| 밀도를 근사해서 다룸 | VAE | 이미지의 밀도를 정의할 수 있지만 모든 설명을 합치는 적분이 어렵다 |
| 직접 표본 생성 | GAN | 생성기가 잡음을 받아 한 번에 표본을 만든다 |
| 반복해서 표본 생성 | score 기반 모델, diffusion, flow matching | 강의 분류표는 표본을 여러 단계에 걸쳐 바꾸는 절차에 초점을 둔다 |

## 압축한 사진에서 새 사진으로

### 원본을 복원하는 학습

autoencoder는 인코더 $h$로 입력 $x$를 짧은 벡터 $z=h(x)$로 바꾸고 디코더 $g$로 $\hat x=g(z)$를 만든다. $z$를 latent 벡터라고 한다. 픽셀에서는 직접 보이지 않지만 디코더가 이미지를 복원할 때 쓰는 수들의 묶음이다. $\hat x$ 위의 모자는 원본으로부터 추정하거나 복원한 값임을 나타낸다.

![[assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig04.png]]
*Figure 4: 원본과 복원본 사이에 좁은 벡터를 두고 같은 위치의 픽셀을 비교하는 구조 (15:52)*

강의 화면의 제곱오차를 이미지 $N$장에 걸쳐 쓰면 다음과 같다.

$$
\mathcal L_{\mathrm{AE}}
=\frac{1}{N}\sum_{n=1}^N\lVert x_n-g(h(x_n))\rVert_2^2.
$$

먼저 한 장에서 원본과 복원본의 같은 위치, 같은 색 채널의 밝기를 뺀다. 차이를 제곱해 모든 위치와 채널에 대해 더한 값이 노름 제곱이다. 예를 들어 한 위치의 빨간색이 120에서 115로 복원되면 그 성분이 더하는 오차는 25다. 바깥 합은 사진마다 이 계산을 반복한 뒤 평균을 낸다. 압축 표현을 얻는 것이 목적이면 학습 후에는 인코더를 쓴다. 인코더와 디코더는 데이터에 맞춰 완전연결층, 합성곱층 등으로 구성할 수 있다.

잡음 제거 학습에서는 어느 쪽에 깨끗한 사진을 두는지가 중요하다. 입력 $x$에 잡음을 섞은 $x'$를 인코더에 주고, 출력 $g(h(x'))$는 깨끗한 $x$와 비교한다. 예컨대 오래된 필름에 생기는 잡음을 모사하려면 깨끗한 영상에 그런 잡음을 더해 입력과 정답의 쌍을 만든다. 출력이 입력의 잡음까지 복사하면 손실이 남는다.

![[assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig05.png]]
*Figure 5: 깨끗한 입력에 잡음을 섞는 단계와 깨끗한 원본을 복원 목표로 쓰는 경로 (20:22)*

### 압축하기 쉬운 좌표와 뽑기 쉬운 좌표

축구공 한 장을 픽셀로 저장하려면 숫자가 많이 필요하다. 그러나 같은 장면에서 공의 반지름, 중심 위치, 색, 조명만 바꾼다면 몇 개의 값으로 다양한 사진을 설명할 수 있다. 이렇게 데이터가 고차원 공간에서 작은 수의 자유도를 따라 변한다는 생각이 강의에서 소개하는 매니폴드 학습의 출발점이다.

일반 autoencoder는 실제 입력이 도착한 좌표에서 잘 복원하면 된다. 100차원 벡터를 임의로 채우면 인코더가 훈련 중 거의 보내지 않은 영역에 도착할 수 있다. 그곳에서는 디코더가 어떤 이미지를 출력해야 할지 배울 기회가 적다. 그래서 훈련 사진의 복원이 좋아도 임의 표본의 품질은 낮을 수 있다.

![[assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig06.png]]
*Figure 6: 한 점에 부호화하는 AE와 분포에서 벡터를 뽑는 VAE의 비교 (25:24)*

VAE에서는 각 입력을 중심과 폭이 있는 분포에 대응시킨다. 학습 중 중심 주변에서 자주 뽑히는 여러 벡터를 디코더가 접한다. 이 분포들이 생성에 쓸 공통 분포와 지나치게 멀어지지 않도록 조절하는 항도 필요하다. 어느 분포를 무엇과 비교하는지 알려면 먼저 조건부확률의 방향을 구분해야 한다.

## 베이즈 규칙에서 인코더가 필요한 이유까지

### 하나의 결합분포를 읽는 두 방향

조건부 표기 $p(a\mid b)$는 $b$가 주어졌을 때의 $a$ 분포다. 세로선 오른쪽을 먼저 읽으면 방향을 기억하기 쉽다. $x$와 $z$가 함께 나타나는 결합분포를 두 순서로 분해하면 베이즈 규칙이 나온다.

$$
p(x,z)=p(x)p(z\mid x)=p(z)p(x\mid z),
\qquad
p(z\mid x)=\frac{p(x\mid z)p(z)}{p(x)}.
$$

| 기호 | VAE에서 읽는 법 |
|---|---|
| $p(z)$ | 사전분포. 이미지를 보기 전에 벡터를 어디서 뽑을지 정한다 |
| $p_\theta(x\mid z)$ | 주어진 벡터에서 디코더가 정의하는 이미지 분포. 실제 $x$에 대입하면 그 $z$가 $x$를 얼마나 잘 설명하는지 우도로 평가한다 |
| $p_\theta(x)$ | 주변우도 또는 evidence. 모델이 가능한 모든 $z$를 고려한 뒤 $x$에 주는 값이다 |
| $p_\theta(z\mid x)$ | 모델의 사후분포. 이미지 한 장을 본 뒤 어떤 $z$가 그 이미지를 설명할 만한지 나타낸다 |
| $q_\phi(z\mid x)$ | 인코더가 계산하는 근사 사후분포. $\phi$는 인코더의 파라미터다 |

![[assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig07.png]]
*Figure 7: 베이즈 규칙에서 조건의 방향을 바꾸는 식과 사건을 네 조각으로 나눈 주변화 도식 (32:20)*

### 휴대폰 고장률로 계산하는 주변화

강의의 휴대폰 예시에서 $x$를 ‘고장’, $z$를 ‘제조사’로 읽어 보자. 전체 고장률을 계산하려면 제조사별 고장률과 각 제조사의 구매 비중이 모두 필요하다. 아래 수치는 계산을 설명하기 위한 가정이다. 두 회사가 시장 전체를 차지하고 A 구매 비중은 80%, B 구매 비중은 20%라고 하자. 각각의 고장률이 1%, 5%라면 휴대폰 1만 대에서 A 제품 고장은 약 80대, B 제품 고장은 약 100대다.

$$
p(x)=\sum_z p(x\mid z)p(z)
=0.01\times0.80+0.05\times0.20=0.018.
$$

전체 고장률은 1.8%다. 반대로 이미 고장 난 한 대의 제조사를 추론하면 B일 확률은 $\frac{100}{180}\approx55.6\%$다. 이것이 $p(z=\mathrm B\mid x)$다. B 제품의 고장률 5%와 수치가 다른 이유는 분모가 달라졌기 때문이다. 전자는 고장 난 180대 중의 비중이고 후자는 B 제품 2천 대 중의 비중이다.

### 모든 벡터에 대한 적분

VAE에서 $z$는 연속 벡터이므로 제조사에 대한 합이 적분으로 바뀐다. 모델은 사전분포와 디코더로 결합분포를 정의한다. 따라서 디코더를 한 번 실행했을 때의 우도와 모델 전체의 주변우도는 계산 범위가 다르다.

$$
p_\theta(x)=\int p_\theta(x\mid z)p(z)\,dz,
\qquad
p_\theta(z\mid x)=\frac{p_\theta(x\mid z)p(z)}{p_\theta(x)}.
$$

어떤 $z$에서 디코더가 $x$에 높은 우도를 주더라도 그 $z$가 사전분포에서 거의 나오지 않으면 전체 적분에 주는 기여는 작다. 반대로 흔한 $z$라도 $x$를 잘 설명해야 기여가 크다. 고차원 $z$와 비선형 디코더에서는 이 가중합을 정확하고 효율적으로 계산하기 어렵다. 연속변수라서 모든 적분이 불가능한 것이 아니라, 여기서 필요한 적분에 편리한 계산식이 없다는 뜻이다.

![[assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig08.png]]
*Figure 8: 정확한 사후분포의 분모에 남는 적분과 이를 우회하는 인코더 (36:58)*

베이즈 식 자체는 성립하지만 분모에 바로 그 적분이 들어 있다. 그래서 이미지마다 정확한 사후분포를 구하는 대신, 신경망 하나가 $x$를 보고 근사 분포 $q_\phi(z\mid x)$를 출력하도록 학습시킨다. 강의 초반의 $p(x)$는 데이터를 낳은 실제 분포이고, 이 유도에서의 $p_\theta(x)$는 현재 디코더와 사전분포가 정의한 모델의 값이다.

## 한 이미지에서 벡터 하나를 뽑는 과정

### 입력마다 바뀌는 평균과 폭

강의의 인코더는 대각 가우시안 분포를 쓴다. 이미지 한 장을 받으면 $d$차원 벡터 두 개를 출력한다. $\mu_\phi(x)$는 각 latent 좌표의 중심이고 $\sigma_\phi(x)$는 각 좌표의 표준편차다. $\sigma$를 제곱한 값이 분산이다. 이 수들은 해당 **이미지를 설명하는 $z$의 통계량**이다. 사진 속 픽셀 밝기의 평균과 표준편차를 재는 연산과 구분해야 한다.

$$
q_\phi(z\mid x)=\mathcal N\!\left(\mu_\phi(x),
          \operatorname{diag}(\sigma_\phi^2(x))\right),
\qquad p(z)=\mathcal N(\mathbf 0,I_d).
$$

$\operatorname{diag}$는 좌표별 분산을 대각선에 놓은 공분산 행렬이다. 오른쪽 식에서 $\mathbf 0$은 길이 $d$의 영벡터이고 $I_d$는 대각선만 1인 단위행렬이다. 따라서 사전분포에서는 모든 좌표의 평균이 0, 분산이 1이고 좌표들이 서로 독립이다. 사전분포의 모양은 고정되어 있고, 인코더의 분포는 손글씨 한 장이 바뀔 때마다 달라질 수 있다.

![[assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig09.png]]
*Figure 9: 입력에 따라 달라지는 정규분포와 생성 때 사용하는 고정 표준정규분포 (40:19)*

### 잡음을 분리하면 미분할 수 있는 이유

분포에서 이미 뽑은 값 $z$ 하나만 건네면, 평균이나 폭을 조금 바꾸었을 때 ‘같은 추첨 결과’가 어디로 움직이는지 알기 어렵다. 재파라미터화(reparameterization trick)는 무작위성을 인코더와 무관한 잡음 $\epsilon$에 모아 둔다. 인코더의 출력에서 디코더의 입력까지는 곱셈과 덧셈으로 연결한다.

$$
\epsilon\sim\mathcal N(\mathbf 0,I_d),\qquad
z=\mu_\phi(x)+\sigma_\phi(x)\odot\epsilon.
$$

$\odot$는 같은 위치의 두 성분을 곱하는 기호다. 한 좌표에서 $\mu=2$, $\sigma=0.5$, 뽑힌 $\epsilon=-1$이라면 $z=1.5$다. 이 잡음을 고정한 채 평균만 2.1로 바꾸면 $z$도 1.6으로 움직인다. 폭을 바꾸었을 때는 잡음의 값만큼 변화 방향과 크기가 달라진다.

$$
\frac{\partial z_j}{\partial\mu_j}=1,\qquad
\frac{\partial z_j}{\partial\sigma_j}=\epsilon_j.
$$

따라서 디코더에서 계산한 손실의 변화량을 $z$를 거쳐 인코더까지 전달할 수 있다. 매번 새 $\epsilon$을 뽑으면 $z$의 평균은 $\mu$, 분산은 $\sigma^2$다. 원하는 분포에서 뽑는 성질과 역전파에 필요한 계산 경로를 동시에 확보한 셈이다.

![[assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig10.png]]
*Figure 10: 인코더의 평균과 표준편차에 독립 잡음을 결합해 디코더로 보내는 계산 경로 (43:09)*

## 로그 주변우도의 하한 유도

학습에 필요한 두 조건은 그림의 서로 다른 위치에서 작용한다. 위쪽에서는 디코더가 원본 $x$를 얼마나 잘 설명하는지 평가한다. 아래쪽에서는 인코더의 분포가 공통 사전분포에서 얼마나 벗어났는지 평가한다. 이 두 항의 부호와 조합은 로그 주변우도를 전개하면 나온다.

![[assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig11.png]]
*Figure 11: 입출력 이미지를 잇는 재구성 항과 두 분포를 비교하는 정규화 항 (45:29)*

### 한 이미지의 로그우도를 기댓값으로 쓰기

학습 목표는 훈련 이미지들에 모델이 높은 우도를 주는 것이다. 독립 표본 $N$장에 대한 우도는 각 이미지 우도의 곱이다. 로그는 단조증가하므로 최적의 파라미터를 바꾸지 않으면서 이 곱을 $\sum_n\log p_\theta(x_n)$으로 바꾼다. 작은 확률을 계속 곱할 때의 수치 문제도 줄어든다. 아래에서는 한 장 $x$를 고정하고, 식을 짧게 쓰기 위해 $q(z)=q_\phi(z\mid x)$로 둔다.

$q$는 정규화된 분포이므로 $\int q(z)\,dz=1$이다. $\log p_\theta(x)$는 이미 $z$를 주변화한 수라서 적분 안팎 어디에 두어도 값이 같다.

$$
\log p_\theta(x)
=\log p_\theta(x)\int q(z)\,dz
=\int q(z)\log p_\theta(x)\,dz.
$$

### 베이즈 식을 대입하고 로그를 세 항으로 나누기

베이즈 규칙을 $p_\theta(x)$에 대해 풀면 $p_\theta(x)=p_\theta(x\mid z)p(z)/p_\theta(z\mid x)$다. 로그 안에 이를 대입하고 $q(z)/q(z)=1$을 곱한다. 그러면 인코더 $q$를 사전분포와 한 번, 정확한 사후분포와 한 번 비교할 수 있다.

$$
\log p_\theta(x)=
\int q(z)\log\!\left[
 p_\theta(x\mid z)
 \frac{p(z)}{q(z)}
 \frac{q(z)}{p_\theta(z\mid x)}
\right]dz.
$$

곱의 로그는 로그들의 합이다. 가운데 분수를 뒤집을 때만 마이너스가 붙는다. 아래 세 줄은 모두 같은 $q(z)$로 가중한 적분이다.

$$
\begin{aligned}
\log p_\theta(x)
={}&\int q(z)\log p_\theta(x\mid z)\,dz\\
 &-\int q(z)\log\frac{q(z)}{p(z)}\,dz\\
 &+\int q(z)\log\frac{q(z)}{p_\theta(z\mid x)}\,dz.
\end{aligned}
$$

![[assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig12.png]]
*Figure 12: 로그 안의 곱을 세 항으로 분리하고 사후분포와의 KL 항을 분리하는 유도 (49:58)*

첫 줄은 재구성 로그우도의 **기댓값**이다. $x$는 한 장으로 고정한다. 그 이미지의 인코더 분포에서 자주 뽑히는 $z$일수록 디코더의 점수 $\log p_\theta(x\mid z)$를 평균에 많이 반영한다. 예를 들어 가능한 두 설명의 가중치가 0.8과 0.2이고 디코더의 로그 점수가 각각 −1과 −4라면 평균은 $(0.8)(-1)+(0.2)(-4)=-1.6$이다. 연속 $z$에서는 같은 계산을 적분으로 쓴다.

### 두 KL 항의 기준 분포와 부호

KL divergence는 한 분포에서 자주 나오는 값에 두 분포가 얼마나 다른 밀도를 부여하는지 재는 양이다. $D_{\mathrm{KL}}(q\Vert r)=\int q(z)\log(q(z)/r(z))\,dz$에서 **앞에 쓰인 $q$가 평균의 가중치**도 정한다. 분포의 순서를 바꾸면 값이 달라질 수 있다. KL은 0 이상이고 두 분포가 거의 모든 곳에서 같으면 0이다.

![[assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig13.png]]
*Figure 13: 이산 합과 연속 적분으로 쓴 KL divergence의 정의 및 순서를 바꾸었을 때의 비대칭성 (53:35)*

| 앞 식의 항 | 비교하는 두 대상 | 학습에서의 역할 |
|---|---|---|
| 둘째 줄의 KL | 인코더와 사전분포 $p(z)$ | 둘 다 정의되어 있어 계산할 수 있다. 하한에서 이 값을 뺀다 |
| 셋째 줄의 KL | 인코더와 정확한 사후분포 $p_\theta(z\mid x)$ | 정확한 사후분포에 어려운 주변우도가 들어 있다. 이 항은 로그 주변우도와 하한 사이의 간격이다 |

앞의 두 줄을 합친 값이 evidence lower bound, 곧 ELBO다. 셋째 줄의 KL이 음수가 될 수 없으므로 아래 부등호의 방향이 정해진다.

$$
\begin{aligned}
\mathcal L_{\mathrm{ELBO}}(x)
&=\mathbb E_{q_\phi(z\mid x)}[\log p_\theta(x\mid z)]
-D_{\mathrm{KL}}\!\left(q_\phi(z\mid x)\Vert p(z)\right),\\
\log p_\theta(x)-\mathcal L_{\mathrm{ELBO}}(x)
&=D_{\mathrm{KL}}\!\left(q_\phi(z\mid x)\Vert p_\theta(z\mid x)\right)\geq 0.
\end{aligned}
$$

$\theta$를 고정하면 로그 주변우도도 고정된다. 이때 인코더를 조정해 하한을 높이는 것은 정확한 사후분포와의 간격을 줄이는 일이다. 두 분포가 일치하면 하한은 로그 주변우도와 같아진다. 실제 학습에서는 $\phi$와 $\theta$를 함께 바꾸므로 하한의 증가량이 곧 로그 주변우도의 증가량이라는 결론까지 따르지는 않는다.

## 손실을 실제로 계산하는 방법

학습 코드에서 최소화할 손실은 ELBO에 음수를 붙인 값이다. 따라서 재구성 로그우도 앞에는 마이너스, 사전분포와의 KL 앞에는 플러스가 온다.

$$
\mathcal J(x)=-\mathbb E_{q_\phi(z\mid x)}[\log p_\theta(x\mid z)]
+D_{\mathrm{KL}}\!\left(q_\phi(z\mid x)\Vert p(z)\right).
$$

![[assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig14.png]]
*Figure 14: 한 이미지의 재구성 기댓값을 추정하는 식과 좌표별 가우시안 KL 계산식 (57:16)*

### 재구성 항을 픽셀별로 계산하기

강의 화면은 높이 $a$, 너비 $b$인 RGB 이미지의 각 채널 밝기 0~255를 256칸의 원핫 벡터로 바꾼다. 예컨대 밝기 57은 57에 해당하는 칸만 1이고 나머지는 0이다. 그러면 한 이미지가 $a\times b\times3\times256$개의 이진 성분으로 표현된다. 화면의 베르누이 디코더는 각 칸이 1일 확률을 예측한다.

한 칸의 정답을 $x_i\in\{0,1\}$, 디코더가 그 칸에 준 확률을 $r_i(z)$라고 하자. $z$가 주어졌을 때 각 칸을 독립 베르누이로 모델링하면 전체 우도는 각 칸 우도의 곱이다. 로그를 취하고 부호를 바꾸면 픽셀 위치, 색 채널, 밝기 칸 전체에 대한 합을 얻는다.

$$
-\log p_\theta(x\mid z)
=-\sum_i\left[x_i\log r_i(z)+(1-x_i)\log(1-r_i(z))\right].
$$

정답이 1이면 첫 항만 남는다. 그 칸에 0.9를 예측한 손실은 $-\log 0.9\approx0.105$이고 0.1을 예측하면 약 2.303이다. 정답이 0이면 둘째 항만 남으므로 낮은 예측 확률이 유리하다. 이것이 이진 교차 엔트로피가 재구성 손실로 등장하는 이유다. 원핫은 정답의 표현 방식이다. 256개의 독립 베르누이 확률의 합이 1일 필요는 없으며, 256개 중 정확히 하나를 선택하는 범주분포를 모델링할 때와는 우도식이 다르다.

### ‘표본 하나’가 가리키는 대상

위 픽셀 합을 계산하는 동안에는 $z$ 하나를 고정했다. 하지만 ELBO가 원하는 것은 $z$를 바꿔 가며 구한 그 합의 기댓값이다. 이미지 한 장당 $L$번 뽑아 평균을 낸다면 다음 식이 된다.

$$
-\mathbb E_q[\log p_\theta(x\mid z)]
\ \approx\ -\frac{1}{L}\sum_{\ell=1}^L
\log p_\theta(x\mid z^{(\ell)}),
\qquad z^{(\ell)}\sim q_\phi(z\mid x).
$$

화면에서 $L=1$은 **훈련 이미지 한 장당 latent 표본 하나**라는 뜻이다. 선택한 $z$에서 원본의 모든 이진 성분을 비교하고, 다른 훈련 이미지도 각각 자신의 인코더 분포에서 표본을 뽑는다. 한 번의 평가는 흔들리지만 여러 이미지와 학습 반복에 걸쳐 기댓값을 추정한다. 표본 하나가 기댓값과 정확히 같다고 가정하는 것은 아니다.

### 가우시안 KL을 좌표별로 계산하기

둘째 항은 두 분포의 형태를 알고 있어 샘플링 없이 계산한다. 대각 가우시안 $q$의 한 좌표에서 $\mathbb E_q[(z_j-\mu_j)^2]=\sigma_j^2$이고 $\mathbb E_q[z_j^2]=\mu_j^2+\sigma_j^2$다. 이 두 값을 가우시안 로그 밀도 비에 대입하고 $d$개 좌표를 더하면 다음 식을 얻는다.

$$
D_{\mathrm{KL}}\big(q_\phi(z\mid x)\Vert\mathcal N(\mathbf 0,I_d)\big)
=\frac{1}{2}\sum_{j=1}^d
\big(\mu_j^2+\sigma_j^2-1-\log\sigma_j^2\big).
$$

한 좌표가 $\mu_j=0,\sigma_j=1$이면 기여는 0이다. 폭을 그대로 두고 평균만 2로 옮기면 그 좌표의 KL은 2다. 반대로 복원만 쉽게 하려고 폭을 0에 가깝게 좁히면 $-\log\sigma_j^2$가 커진다. 이 때문에 인코더는 사진마다 점 하나를 따로 지정하거나 공통 중심에서 멀리 벗어날 때 비용을 치른다. 재구성 항까지 함께 보면 사진을 구별할 정보와 공통 분포에서 뽑기 쉬운 구조 사이의 균형이 생긴다.

## 학습한 디코더에서 새 이미지 생성하기

강의의 128차원 예시에서는 표준정규분포에서 좌표 128개를 독립적으로 뽑아 벡터 하나를 만든다. 이를 디코더에 주면 이미지 분포가 결정된다. 간단한 정규분포에서 복잡한 얼굴이 나올 수 있는 이유는 디코더가 좌표의 조합을 픽셀 패턴으로 변환하는 비선형 함수를 학습했기 때문이다. 이미지의 픽셀 자체가 정규분포를 따라야 하는 것은 아니다.

![[assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig15.png]]
*Figure 15: 표준정규분포에서 디코더로 이어지는 생성 경로와 사후분포 붕괴 조건 (58:50)*

| 작업 | 주어진 정보 | $z$를 얻는 곳 | 디코더의 결과를 어떻게 쓰는가 |
|---|---|---|---|
| 학습 | 실제 이미지 $x$ | $q_\phi(z\mid x)$ | 원본에 부여한 우도로 손실을 계산한다 |
| 복원 | 다시 그릴 이미지 $x$ | 해당 이미지의 인코더 분포 | 디코더 출력을 같은 이미지와 비교한다 |
| 무조건 생성 | 사전분포 | $p(z)$ | 새 이미지 분포를 얻고 이미지를 생성한다 |
| 조건부 생성 | 원하는 레이블 $y$와 사전분포 | 강의 예시에서는 $p(z)$ | $p_\theta(x\mid z,y)$에서 조건에 맞는 이미지를 만든다 |

### 사후분포 붕괴와 흐릿한 복원

모든 입력에 대해 $q_\phi(z\mid x)$가 똑같은 표준정규분포가 된 극단을 생각해 보자. 서로 다른 두 사진을 인코더에 주어도 뽑히는 $z$의 분포가 같다. 따라서 $z$만 보아서는 어느 사진에서 왔는지 알아낼 수 없다. 디코더가 $z$를 거의 쓰지 않고도 이미지를 잘 설명할 수 있을 때 이런 사후분포 붕괴(posterior collapse)가 생길 수 있다.

강의는 이때 KL 항의 영향력을 조절하는 방법을 설명한다. 손실을 ‘재구성 손실 $+\beta\, D_{\mathrm{KL}}$’로 두면 $\beta=1$은 기본 VAE이고, $\beta\in(0,1)$이면 입력별 차이를 유지하는 데 드는 비용이 줄어든다. 슬라이드에는 학습 도중 가중치를 조절하는 KL annealing도 제시한다. $\beta$를 바꾼 식은 가중 목적함수이므로 기본 ELBO와 구별한다.

강의 말미에는 기본 VAE로 생성한 이미지가 흔히 흐릿하다는 한계도 짚는다. 여러 가능한 결과를 하나의 평균 밝기로 표현하면 세부 윤곽이 약해질 수 있다. 흐린 출력만 보고 사후분포 붕괴를 단정할 수는 없다. 붕괴의 기준은 $z$가 입력별 정보를 얼마나 잃었는지다. 강의는 인코더의 표현 학습 용도와 다음 시간에 다룰 VQ-VAE로 마무리한다.

## 벡터를 움직이거나 조건을 지정하는 생성

### 보간과 속성 방향

얼굴 두 장에 해당하는 벡터를 $z_A,z_B$라고 하자. 두 끝점 사이를 일정 비율로 이동한 좌표는 $z(t)=(1-t)z_A+t z_B$다. $t=0$이면 첫 얼굴, $t=1$이면 둘째 얼굴의 좌표이고 $t=0.5$이면 두 벡터의 중점이다. 중간 벡터도 디코더에 통과시키므로 보간은 이미지 밝기를 직접 섞는 연산과 구분된다.

![[assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig16.png]]
*Figure 16: 얼굴 격자의 가로 방향 시선 변화와 세로 방향 미소 변화, 오른쪽의 속성 조절 예시 (01:03:40)*

그림 왼쪽 격자를 가로로 따라가면 얼굴의 시선이 변하고 세로로 따라가면 웃음의 정도가 변한다. 오른쪽에서는 얼굴을 나타내는 벡터에 특정 방향을 더해 속성을 조절한다. 예를 들어 미소 짓는 얼굴과 덜 웃는 얼굴 사이의 차이 $v=z_{\mathrm{smile}}-z_{\mathrm{neutral}}$를 구했다고 하자. 다른 얼굴의 좌표에 $\alpha v$를 더했을 때도 미소의 정도가 바뀐다면 $v$를 미소에 대응하는 방향으로 해석할 수 있다. 특정 좌표 하나가 모든 얼굴에서 미소만 조절한다고 전제할 필요는 없다.

강의는 손글씨 실습도 두 가지로 소개한다. 기본 실습은 MNIST 이미지를 2차원 좌표로 보내고 원본과 복원 결과를 비교한다. 심화 실습은 합성곱층을 사용하고 2차원 공간의 여러 위치를 디코더에 통과시켜 숫자 격자를 만든다. 얼굴 격자와 마찬가지로 여기서도 인접한 칸의 모양이 어떻게 바뀌는지 읽는다.

![[assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig17.png]]
*Figure 17: 2차원 손글씨 표현을 복호화하는 MNIST 실습과 숫자 모양이 바뀌는 격자 (01:05:25)*

### 같은 숫자 안에서 필체만 바꾸는 조건부 생성

일반 VAE에서 사전분포로부터 $z$를 뽑으면 어떤 숫자가 나올지도 표본에 따라 달라진다. 조건부 VAE(cVAE)에서는 이미지 종류를 지정하는 값 $y$를 별도로 준다. 학습할 때 인코더는 이미지와 레이블을 함께 읽어 $q_\phi(z\mid x,y)$를 만들고, 디코더는 $z$와 같은 레이블을 받아 $p_\theta(x\mid z,y)$로 원본을 설명한다.

![[assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig18.png]]
*Figure 18: 숫자 레이블을 인코더와 디코더에 함께 전달하는 조건부 생성 구조 (01:07:53)*

강의는 레이블과 무관한 표준정규 사전분포 $p(z)$를 유지한다. 따라서 앞서 유도한 식에서 인코더와 디코더에 $y$를 조건으로 추가하면 $\log p_\theta(x\mid y)$의 하한을 얻는다.

$$
\mathcal L_{\mathrm{cond}}(x,y)
=\mathbb E_{q_\phi(z\mid x,y)}[\log p_\theta(x\mid z,y)]
-D_{\mathrm{KL}}\!\left(q_\phi(z\mid x,y)\Vert p(z)\right).
$$

![[assets/fairlab-2026-physical-ai-lecture-8-variational-autoencoder/fig19.png]]
*Figure 19: 레이블 3을 고정하고 서로 다른 세 벡터에서 생성한 손글씨 (01:09:49)*

그림의 디코더 세 개는 같은 학습된 모델이다. 세 번 모두 $y=3$을 전달하고 $z_1,z_2,z_3$만 새로 뽑았다. 그래서 숫자 종류는 같지만 위쪽 곡선이나 아래쪽 획의 모양이 다르다. 보간 예시에서는 원하는 변화를 낼 방향을 벡터 공간에서 찾아야 했다. cVAE에서는 학습 데이터와 함께 준 레이블이 ‘어떤 종류를 그릴지’를 지정하고 $z$가 그 종류 안의 변이를 담당할 수 있다.

## 핵심 용어

| 용어 | 수식에서 확인할 의미 |
|---|---|
| 주변우도 | 디코더 우도에 사전분포의 가중치를 주고 모든 $z$에 대해 적분한 $p_\theta(x)$ |
| 근사 사후분포 | 이미지를 본 인코더가 정하는 $q_\phi(z\mid x)$ |
| 재파라미터화 | 독립 잡음에서 시작해 곱셈과 덧셈으로 인코더 분포의 표본을 만드는 계산 |
| ELBO | 재구성 로그우도의 기댓값에서 사전분포와의 KL을 뺀 로그 주변우도의 하한 |
| 사후분포 붕괴 | 입력에 따라 달라져야 할 인코더 분포가 사전분포와 거의 같아져 $z$가 입력 정보를 잃는 현상 |

## 관련 페이지

- [[llms/rombach-2022-high-resolution-image-synthesis-with-latent|Latent Diffusion]]은 이미지 압축과 생성을 두 단계로 나눈다. 이 강의에서 다룬 KL 정규화와 저차원 표현이 이미지 생성 시스템 안에서 어떤 역할을 하는지 이어 볼 수 있다.
- [[physical-ai/zhao-2023-learning-fine-grained-bimanual-manipulation|ACT의 양팔 조작 학습]]은 cVAE로 여러 시연의 동작 차이를 표현한다. 숫자 레이블을 조건으로 한 손글씨 생성에서 로봇의 상태와 영상에 조건을 둔 동작 생성으로 넘어가는 예다.
