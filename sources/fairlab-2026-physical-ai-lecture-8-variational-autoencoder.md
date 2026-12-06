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

## 한 줄 요약 (One-line Summary)

VAE는 이미지 한 장을 설명하는 벡터들의 분포를 학습한다. 재구성 항은 벡터에 원본 정보가 남게 하고 KL 항은 생성 때도 뽑을 수 있는 영역에 벡터가 놓이도록 한다.

## 1. 자료 정보 (Document Information)

최용훈의 AI 강의실이 2026년 3월 30일 공개한 피지컬AI 8강이다. 전체 72분의 한국어 자동 자막을 보관하고 강의 화면에서 수식과 예시를 확인했다. 개인 VAE 필기는 베이즈 규칙의 조건 방향, ELBO의 기댓값, 표본 하나로 손실을 계산하는 대목을 풀어 쓸 때 참고했다. [강의 영상](https://www.youtube.com/watch?v=P8Cmi6mC5p8)

| 강의 구간 | 내용 |
|---|---|
| 00분~13분 | 실제 분포와 경험분포, 손글씨 이미지의 결합확률, 생성 모델 분류 |
| 13분~26분 | autoencoder의 재구성, 잡음 제거, 축구공 예시로 본 저차원 표현 |
| 26분~41분 | 베이즈 규칙과 주변화, 근사 사후분포와 사전분포 |
| 41분~54분 | 재파라미터화, 재구성 항과 KL 항, ELBO 유도 |
| 54분~65분 | 베르누이 디코더 학습, 생성, 사후분포 붕괴와 얼굴 보간 |
| 65분~72분 | MNIST 실습 소개, 조건부 생성, 표현 학습과 VQ-VAE 예고 |

## 2. 주요 기여 (Key Contributions)

- 2×2 손글씨 예시로 픽셀 각각의 빈도와 픽셀들의 결합분포가 어떻게 다른지 설명한다.
- autoencoder는 입력을 작은 벡터로 바꾼 뒤 원본을 복원하도록 학습한다. 강의는 임의의 벡터에서 복원을 시도하는 사고 실험으로 VAE에 사전분포가 필요한 이유를 보인다.
- 로그 주변우도를 재구성 기댓값과 두 개의 KL divergence로 전개한다. 각 항을 인코더와 디코더 그림에 대응시키고 실제 학습에 쓸 수 있는 두 항을 추린다.

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

$x$는 이미지 한 장이고 $z$는 그 이미지를 설명하는 latent 벡터다. 인코더 $q_\phi(z\mid x)$는 이미지마다 평균과 표준편차를 출력한다. 디코더 $p_\theta(x\mid z)$는 주어진 $z$에서 가능한 이미지의 분포를 정한다. 모델의 주변우도는 사전분포로 가중한 디코더 우도를 모든 $z$에 대해 적분한 값이다.

학습 때는 표준정규 잡음 $\epsilon$을 뽑아 $z=\mu_\phi(x)+\sigma_\phi(x)\odot\epsilon$으로 바꾼다. 이 표본에서 디코더가 원본에 준 로그우도를 평가한다. 근사 사후분포와 사전분포 사이의 KL은 대각 가우시안 가정에서 좌표별로 직접 계산한다.

한 이미지의 학습 손실은 다음과 같다. 첫 항은 원본에 높은 우도를 줄수록 작고 둘째 항은 인코더 분포가 표준정규분포와 일치할 때 0이다.

$$
-\mathbb E_{q_\phi(z\mid x)}[\log p_\theta(x\mid z)]
+D_{\mathrm{KL}}(q_\phi(z\mid x)\Vert p(z)).
$$

새로 생성할 때는 $p(z)$에서 벡터를 뽑아 디코더에 전달한다. 조건부 VAE에서는 학습 시 인코더와 디코더에 레이블 $y$를 주고 생성 시에는 $z$와 원하는 $y$를 디코더에 전달한다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

강의는 얼굴 시선과 미소의 보간, MNIST의 2차원 격자, 같은 레이블 3에 대한 세 가지 손글씨를 시각적으로 비교한다. 얼굴에서는 인접한 위치 사이의 변화를, 조건부 손글씨 예시에서는 숫자 종류를 유지하면서 획 모양이 바뀌는지를 살핀다. 별도의 성능 비교 수치는 제시하지 않는다.

## 5. 한계와 향후 과제 (Limitations and Future Work)

강한 디코더가 $z$의 정보를 거의 쓰지 않으면 입력별 근사 사후분포가 사전분포에 가까워지는 사후분포 붕괴가 생길 수 있다. 강의는 KL 가중치를 조절하는 방법을 소개한다. 기본 VAE의 흐릿한 생성 결과를 언급하며 다음 강의의 VQ-VAE와 인코더를 활용하는 표현 학습으로 연결한다.

## 6. 관련 연구 (Related Work)

강의는 Kingma와 Welling의 2013년 *Auto-Encoding Variational Bayes*에서 출발한다. 위키의 [[llms/rombach-2022-high-resolution-image-synthesis-with-latent|Latent Diffusion]]은 압축한 이미지 표현을 생성에 쓰는 사례이고, [[physical-ai/zhao-2023-learning-fine-grained-bimanual-manipulation|ACT]]는 조건부 VAE를 로봇 동작 시퀀스에 적용한 사례다.

## 7. 용어집 (Glossary)

| 용어 | 의미 |
|---|---|
| 주변우도 | 가능한 모든 $z$의 기여를 합친 뒤 모델이 이미지 $x$에 부여하는 값 |
| 근사 사후분포 | 이미지 $x$를 설명할 $z$의 분포를 인코더로 근사한 것 |
| 재파라미터화 | 분포에서 뽑는 연산을 독립 잡음과 미분 가능한 변환으로 표현하는 방법 |
| ELBO | 모델의 로그 주변우도보다 작거나 같은 학습 목적함수 |
| 사후분포 붕괴 | 입력에 따른 $z$의 분포 차이가 사라져 $z$가 입력 정보를 거의 담지 못하는 현상 |

## 8. 그림 후보 (Figure Candidates)

| id | 시각 | 설명 | 추출 방식 | 선정 |
|---|---|---|---|---|
| fig01 | 05:26 | 얼굴 사진으로 모델 분포를 추정한 뒤 그 분포에서 새 얼굴을 뽑는 두 단계 | keyframe | 본문 수록 |
| fig02 | 07:58 | 손글씨 한 장을 네 픽셀의 결합확률로 쓰고 숫자 모양이 모이는 영역을 봉우리로 나타낸 그림 | keyframe | 본문 수록 |
| fig03 | 12:44 | 밀도를 다루는 방법과 표본을 만드는 방법에 따라 생성 모델을 배치한 강의 분류표 | keyframe | 본문 수록 |
| fig04 | 15:52 | 원본과 복원본 사이에 좁은 벡터를 두고 같은 위치의 픽셀을 비교하는 구조 | keyframe | 본문 수록 |
| fig05 | 20:22 | 깨끗한 입력에 잡음을 섞는 단계와 깨끗한 원본을 복원 목표로 쓰는 경로 | keyframe | 본문 수록 |
| fig06 | 25:24 | 한 점에 부호화하는 AE와 분포에서 벡터를 뽑는 VAE의 비교 | keyframe | 본문 수록 |
| fig07 | 32:20 | 베이즈 규칙에서 조건의 방향을 바꾸는 식과 사건을 네 조각으로 나눈 주변화 도식 | keyframe | 본문 수록 |
| fig08 | 36:58 | 정확한 사후분포의 분모에 남는 적분과 이를 우회하는 인코더 | keyframe | 본문 수록 |
| fig09 | 40:19 | 입력에 따라 달라지는 정규분포와 생성 때 사용하는 고정 표준정규분포 | keyframe | 본문 수록 |
| fig10 | 43:09 | 인코더의 평균과 표준편차에 독립 잡음을 결합해 디코더로 보내는 계산 경로 | keyframe | 본문 수록 |
| fig11 | 45:29 | 입출력 이미지를 잇는 재구성 항과 두 분포를 비교하는 정규화 항 | keyframe | 본문 수록 |
| fig12 | 49:58 | 로그 안의 곱을 세 항으로 분리하고 사후분포와의 KL 항을 분리하는 유도 | keyframe | 본문 수록 |
| fig13 | 53:35 | 이산 합과 연속 적분으로 쓴 KL divergence의 정의 및 순서를 바꾸었을 때의 비대칭성 | keyframe | 본문 수록 |
| fig14 | 57:16 | 한 이미지의 재구성 기댓값을 추정하는 식과 좌표별 가우시안 KL 계산식 | keyframe | 본문 수록 |
| fig15 | 58:50 | 표준정규분포에서 디코더로 이어지는 생성 경로와 사후분포 붕괴 조건 | keyframe | 본문 수록 |
| fig16 | 01:03:40 | 얼굴 격자의 가로 방향 시선 변화와 세로 방향 미소 변화, 오른쪽의 속성 조절 예시 | keyframe | 본문 수록 |
| fig17 | 01:05:25 | 2차원 손글씨 표현을 복호화하는 MNIST 실습과 숫자 모양이 바뀌는 격자 | keyframe | 본문 수록 |
| fig18 | 01:07:53 | 숫자 레이블을 인코더와 디코더에 함께 전달하는 조건부 생성 구조 | keyframe | 본문 수록 |
| fig19 | 01:09:49 | 레이블 3을 고정하고 서로 다른 세 벡터에서 생성한 손글씨 | keyframe | 본문 수록 |
