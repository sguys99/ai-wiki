---
title: "Scalable Diffusion Models with Transformers"
type: paper
year: 2023
category: llms
authors: "William Peebles, Saining Xie"
venue: "ICCV 2023"
arxiv_id: "2212.09748"
url: "https://openaccess.thecvf.com/content/ICCV2023/papers/Peebles_Scalable_Diffusion_Models_with_Transformers_ICCV_2023_paper.pdf"
raw_path: raw/papers/peebles-2023-scalable-diffusion-models-with-transformers.pdf
raw_filename: "peebles-2023-scalable-diffusion-models-with-transformers.pdf"
source_collection: external
tags: [diffusion-model, transformer, latent-diffusion, image-generation, scaling]
figures:
  - id: fig01
    label: Figure 1
    kind: figure
    file: assets/peebles-2023-scalable-diffusion-models-with-transformers/fig01.png
    raw: raw/papers/peebles-2023-scalable-diffusion-models-with-transformers-figures/fig01.png
    caption: "DiT-XL/2가 두 해상도에서 생성한 ImageNet 이미지 선별 예시"
    page: 1
    bbox_norm: [0.0714,0.1827,0.9009,0.615]
    strategy: caption-region
    curated: false
  - id: fig02
    label: Figure 2
    kind: figure
    file: assets/peebles-2023-scalable-diffusion-models-with-transformers/fig02.png
    raw: raw/papers/peebles-2023-scalable-diffusion-models-with-transformers-figures/fig02.png
    caption: "12개 DiT 구성의 연산량과 FID 및 기존 U-Net 모델과의 비교"
    page: 2
    bbox_norm: [0.0721,0.0833,0.9005,0.3401]
    strategy: caption-region
    curated: false
  - id: fig03
    label: Figure 3
    kind: figure
    file: assets/peebles-2023-scalable-diffusion-models-with-transformers/fig03.png
    raw: raw/papers/peebles-2023-scalable-diffusion-models-with-transformers-figures/fig03.png
    caption: "노이즈가 섞인 latent부터 출력까지의 DiT 구조와 조건 주입 블록"
    page: 3
    bbox_norm: [0.0721,0.0695,0.9148,0.3601]
    strategy: caption-region
    curated: true
  - id: fig04
    label: Figure 4
    kind: figure
    file: assets/peebles-2023-scalable-diffusion-models-with-transformers/fig04.png
    raw: raw/papers/peebles-2023-scalable-diffusion-models-with-transformers-figures/fig04.png
    caption: "한 변이 p인 패치에서 입력 토큰열을 만드는 과정"
    page: 4
    bbox_norm: [0.5218,0.0833,0.8695,0.299]
    strategy: caption-region
    curated: false
  - id: fig05
    label: Figure 5
    kind: figure
    file: assets/peebles-2023-scalable-diffusion-models-with-transformers/fig05.png
    raw: raw/papers/peebles-2023-scalable-diffusion-models-with-transformers-figures/fig05.png
    caption: "DiT-XL/2에 시간과 클래스를 전달하는 네 방식의 학습 곡선"
    page: 5
    bbox_norm: [0.0914,0.0833,0.4584,0.2998]
    strategy: caption-region
    curated: false
  - id: fig06
    label: Figure 6
    kind: figure
    file: assets/peebles-2023-scalable-diffusion-models-with-transformers/fig06.png
    raw: raw/papers/peebles-2023-scalable-diffusion-models-with-transformers-figures/fig06.png
    caption: "패치 크기 또는 모델 크기를 고정했을 때 12개 구성의 FID 변화"
    page: 6
    bbox_norm: [0.0721,0.0833,0.9005,0.3329]
    strategy: caption-region
    curated: false
  - id: fig07
    label: Figure 7
    kind: figure
    file: assets/peebles-2023-scalable-diffusion-models-with-transformers/fig07.png
    raw: raw/papers/peebles-2023-scalable-diffusion-models-with-transformers-figures/fig07.png
    caption: "같은 노이즈와 클래스에서 모델과 패치 크기에 따라 달라지는 생성 이미지"
    page: 7
    bbox_norm: [0.0662,0.0654,0.9078,0.8686]
    strategy: manual
    curated: false
  - id: fig08
    label: Figure 8
    kind: figure
    file: assets/peebles-2023-scalable-diffusion-models-with-transformers/fig08.png
    raw: raw/papers/peebles-2023-scalable-diffusion-models-with-transformers-figures/fig08.png
    caption: "40만 스텝 학습 후 순전파 연산량과 FID의 상관관계"
    page: 8
    bbox_norm: [0.0721,0.0803,0.4777,0.3184]
    strategy: caption-region
    curated: true
  - id: fig09
    label: Figure 9
    kind: figure
    file: assets/peebles-2023-scalable-diffusion-models-with-transformers/fig09.png
    raw: raw/papers/peebles-2023-scalable-diffusion-models-with-transformers-figures/fig09.png
    caption: "누적 학습 연산량에 따른 모델별 FID 곡선"
    page: 8
    bbox_norm: [0.4949,0.0827,0.9014,0.3184]
    strategy: caption-region
    curated: false
  - id: fig10
    label: Figure 10
    kind: figure
    file: assets/peebles-2023-scalable-diffusion-models-with-transformers/fig10.png
    raw: raw/papers/peebles-2023-scalable-diffusion-models-with-transformers-figures/fig10.png
    caption: "이미지당 샘플링 연산량과 FID를 모델 크기별로 비교한 결과"
    page: 9
    bbox_norm: [0.4949,0.0833,0.9005,0.2908]
    strategy: caption-region
    curated: false
  - id: tab01
    label: Table 1
    kind: table
    file: assets/peebles-2023-scalable-diffusion-models-with-transformers/tab01.png
    raw: raw/papers/peebles-2023-scalable-diffusion-models-with-transformers-figures/tab01.png
    caption: "패치 한 변이 4일 때 네 모델의 깊이와 너비 및 연산량"
    page: 5
    bbox_norm: [0.5075,0.0838,0.8912,0.1729]
    strategy: table-region
    curated: false
  - id: tab02
    label: Table 2
    kind: table
    file: assets/peebles-2023-scalable-diffusion-models-with-transformers/tab02.png
    raw: raw/papers/peebles-2023-scalable-diffusion-models-with-transformers-figures/tab02.png
    caption: "ImageNet 256×256에서 모델별 생성 품질과 다양성"
    page: 9
    bbox_norm: [0.0722,0.0844,0.4788,0.3216]
    strategy: manual
    curated: true
  - id: tab03
    label: Table 3
    kind: table
    file: assets/peebles-2023-scalable-diffusion-models-with-transformers/tab03.png
    raw: raw/papers/peebles-2023-scalable-diffusion-models-with-transformers-figures/tab03.png
    caption: "ImageNet 512×512에서 모델별 생성 품질과 다양성"
    page: 9
    bbox_norm: [0.0722,0.3554,0.4788,0.5176]
    strategy: manual
    curated: true
---

## 한 줄 요약 (One-line Summary)

DiT는 압축한 이미지를 패치 토큰으로 나누고 Transformer로 노이즈를 예측한다. ImageNet에서 모델을 키우거나 패치를 작게 잘라 순전파 연산량을 늘렸을 때 생성 이미지의 품질이 개선됐다.

## 1. 자료 정보 (Document Information)

William Peebles와 Saining Xie가 ICCV 2023에 발표한 논문의 CVF 공개본이다(4195~4205쪽). [[llms/peebles-2022-scalable-diffusion-models-with-transformers|2022년 arXiv에 공개한 같은 연구]]의 부록은 별도 위키에서 다룬다. 여기서 그림과 표 번호는 학회판을 따른다.

## 2. 주요 기여 (Key Contributions)

- 기존 latent diffusion의 이미지 압축기와 확산 학습 방식을 유지하면서 노이즈를 예측하는 U-Net을 Transformer로 교체했다.
- 클래스와 확산 시점을 전달하는 네 가지 방식 중 잔차 경로의 배율을 0에서 시작하는 adaLN-Zero가 가장 낮은 FID를 기록했다.
- 모델 크기 네 종류와 패치 크기 세 종류를 조합한 12개 구성에서 파라미터 수가 거의 같은 모델도 입력 토큰 수에 따라 품질이 달라졌다.

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

학습에는 Stable Diffusion의 VAE를 사용한다. VAE는 이미지를 더 작은 격자인 latent로 압축하고 격자에서 이미지를 복원하는 모델이다. DiT는 노이즈를 더한 격자를 패치로 나눠 처리한 뒤 패치마다 노이즈와 대각 공분산을 예측한다(그림 3, 4).

256×256 이미지에 대응하는 32×32 격자에서는 패치 한 변이 8, 4, 2일 때 각각 16개, 64개, 256개 토큰이 생긴다. 저자들은 배치 크기 256, 고정 학습률 0.0001로 학습했다. 생성 품질은 주로 DDPM 샘플링 250단계로 생성한 이미지 5만 장의 FID로 평가했다. FID가 낮을수록 실제 이미지와 생성 이미지의 특징 분포가 가깝다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

| 실험 | 조건 | 결과 |
|---|---|---|
| 조건 전달 방식(그림 5) | DiT-XL/2, 학습 40만 스텝 | adaLN-Zero의 FID는 조건 토큰을 이어 붙인 모델의 절반에 가까웠다 |
| 모델 크기와 패치 크기(그림 8) | 12개 구성, 학습 40만 스텝 | 순전파 연산량과 FID의 상관계수는 −0.93이었다 |
| ImageNet 256×256(표 2) | DiT-XL/2, 학습 700만 스텝 | guidance 미적용 FID 9.62, 강도 1.5에서 2.27 |
| ImageNet 512×512(표 3) | 별도 DiT-XL/2, 학습 300만 스텝 | guidance 미적용 FID 12.03, 강도 1.5에서 3.04 |
| 샘플링 비용(그림 10) | L/2 1,000단계와 XL/2 128단계 | 이미지당 80.7과 15.2 Tflops를 사용하고 FID-10K는 각각 25.9와 23.7이었다 |

## 5. 한계와 향후 과제 (Limitations and Future Work)

실험 데이터는 클래스가 주어진 ImageNet 이미지다. 텍스트 조건 생성으로 확장하거나 더 큰 모델과 더 많은 토큰을 시험하는 일은 후속 과제다. 조건을 강하게 반영하면 FID가 낮아져도 실제 데이터의 다양성을 포괄하는 정도인 recall은 하락할 수 있다.

## 6. 관련 연구 (Related Work)

[[llms/rombach-2022-high-resolution-image-synthesis-with-latent|Latent Diffusion]]은 압축된 격자에서 diffusion model을 학습하는 토대를 제공했다. [[physical-ai/dsba-2026-physical-ai-seminar-c03-s02-dit-fast|DSBA 피지컬 AI 세미나 C03-S02]]는 전반부에서 이 논문의 패치 분할과 조건 주입, 연산량 실험을 해설한다. 후반부의 FAST는 로봇 명령의 토큰화를 다룬 별도 연구다.

## 7. 용어집 (Glossary)

| 용어 | 논문에서의 뜻 |
|---|---|
| DiT-XL/2 | XL 크기의 Transformer와 한 변이 2인 latent 패치를 조합한 모델 |
| adaLN-Zero | 조건에 따라 정규화 출력을 바꾸고 잔차 경로의 배율을 0에서 학습하는 블록 |
| FID-50K | 생성 이미지 5만 장과 실제 이미지의 특징 분포를 비교한 거리 |
| Gflops | 이 논문에서는 순전파 한 번에 수행하는 부동소수점 연산 10억 회 단위 |

## 8. 그림 후보 (Figure Candidates)

| id | page | caption | strategy | 추천 |
|---|---|---|---|---|
| fig01 | 1 | DiT-XL/2가 두 해상도에서 생성한 ImageNet 이미지 선별 예시 | caption-region | 보관 |
| fig02 | 2 | 12개 DiT 구성의 연산량과 FID 및 기존 U-Net 모델과의 비교 | caption-region | 보관 |
| fig03 | 3 | 노이즈가 섞인 latent부터 출력까지의 DiT 구조와 조건 주입 블록 | caption-region | 위키 수록 |
| fig04 | 4 | 한 변이 p인 패치에서 입력 토큰열을 만드는 과정 | caption-region | 보관 |
| fig05 | 5 | DiT-XL/2에 시간과 클래스를 전달하는 네 방식의 학습 곡선 | caption-region | 보관 |
| fig06 | 6 | 패치 크기 또는 모델 크기를 고정했을 때 12개 구성의 FID 변화 | caption-region | 보관 |
| fig07 | 7 | 같은 노이즈와 클래스에서 모델과 패치 크기에 따라 달라지는 생성 이미지 | manual | 보관 |
| fig08 | 8 | 40만 스텝 학습 후 순전파 연산량과 FID의 상관관계 | caption-region | 위키 수록 |
| fig09 | 8 | 누적 학습 연산량에 따른 모델별 FID 곡선 | caption-region | 보관 |
| fig10 | 9 | 이미지당 샘플링 연산량과 FID를 모델 크기별로 비교한 결과 | caption-region | 보관 |
| tab01 | 5 | 패치 한 변이 4일 때 네 모델의 깊이와 너비 및 연산량 | table-region | 보관 |
| tab02 | 9 | ImageNet 256×256에서 모델별 생성 품질과 다양성 | manual | 위키 수록 |
| tab03 | 9 | ImageNet 512×512에서 모델별 생성 품질과 다양성 | manual | 위키 수록 |
