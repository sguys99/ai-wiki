---
title: "U-DiTs: Downsample Tokens in U-Shaped Diffusion Transformers"
type: paper
year: 2024
category: llms
raw_path: raw/papers/tian-2024-u-dits-downsample-tokens-in-u-shaped.pdf
raw_filename: "tian-2024-u-dits-downsample-tokens-in-u-shaped.pdf"
source_collection: external
authors: "Yuchuan Tian, Zhijun Tu, Hanting Chen, Jie Hu, Chao Xu, Yunhe Wang"
arxiv_id: "2405.02730v1"
url: "https://arxiv.org/html/2405.02730v1"
tags: [u-dit, u-net, dit, diffusion, self-attention]
figures:
  - id: fig01
    label: Figure 1
    kind: figure
    file: assets/tian-2024-u-dits-downsample-tokens-in-u-shaped/fig01.png
    raw: raw/papers/tian-2024-u-dits-downsample-tokens-in-u-shaped-figures/fig01.png
    caption: "40만 스텝에서 U-DiT와 기존 Transformer 계열의 연산량과 FID 비교"
    page: 2
    bbox_norm: [0.19, 0.0834, 0.4862, 0.2502]
    strategy: caption-region
    curated: false
  - id: fig02
    label: Figure 2
    kind: figure
    file: assets/tian-2024-u-dits-downsample-tokens-in-u-shaped/fig02.png
    raw: raw/papers/tian-2024-u-dits-downsample-tokens-in-u-shaped-figures/fig02.png
    caption: "학습 20만~80만 스텝 사이의 모델별 FID 변화"
    page: 2
    bbox_norm: [0.5138, 0.0833, 0.81, 0.2502]
    strategy: caption-region
    curated: false
  - id: fig03
    label: Figure 3
    kind: figure
    file: assets/tian-2024-u-dits-downsample-tokens-in-u-shaped/fig03.png
    raw: raw/papers/tian-2024-u-dits-downsample-tokens-in-u-shaped-figures/fig03.png
    caption: "단일 해상도 DiT에서 U자형 배치로 옮긴 뒤 attention 입력을 나누는 과정"
    page: 3
    bbox_norm: [0.1667, 0.0833, 0.8333, 0.3126]
    strategy: caption-region
    curated: false
  - id: fig04
    label: Figure 4
    kind: figure
    file: assets/tian-2024-u-dits-downsample-tokens-in-u-shaped/fig04.png
    raw: raw/papers/tian-2024-u-dits-downsample-tokens-in-u-shaped-figures/fig04.png
    caption: "학습 횟수에 따라 U-DiT-B와 U-DiT-L이 생성한 이미지 변화"
    page: 6
    bbox_norm: [0.1667, 0.5336, 0.8333, 0.7628]
    strategy: caption-region
    curated: false
  - id: fig05
    label: Figure 5
    kind: figure
    file: assets/tian-2024-u-dits-downsample-tokens-in-u-shaped/fig05.png
    raw: raw/papers/tian-2024-u-dits-downsample-tokens-in-u-shaped-figures/fig05.png
    caption: "100만 스텝 학습한 U-DiT-L의 동물과 사물 생성 예시"
    page: 8
    bbox_norm: [0.1667, 0.0833, 0.8333, 0.4341]
    strategy: caption-region
    curated: false
  - id: tab01
    label: Table 1
    kind: table
    file: assets/tian-2024-u-dits-downsample-tokens-in-u-shaped/tab01.png
    raw: raw/papers/tian-2024-u-dits-downsample-tokens-in-u-shaped-figures/tab01.png
    caption: "단일 해상도와 U자형 배치, 토큰 분할을 차례로 비교한 소규모 실험"
    page: 4
    bbox_norm: [0.2186, 0.1964, 0.7777, 0.2927]
    strategy: table-region
    curated: false
  - id: tab02
    label: Table 2
    kind: table
    file: assets/tian-2024-u-dits-downsample-tokens-in-u-shaped/tab02.png
    raw: raw/papers/tian-2024-u-dits-downsample-tokens-in-u-shaped-figures/tab02.png
    caption: "같은 40만 스텝을 학습한 DiT와 U-DiT의 크기별 지표"
    page: 5
    bbox_norm: [0.2313, 0.5132, 0.765, 0.7484]
    strategy: table-region
    curated: false
  - id: tab03
    label: Table 3
    kind: table
    file: assets/tian-2024-u-dits-downsample-tokens-in-u-shaped/tab03.png
    raw: raw/papers/tian-2024-u-dits-downsample-tokens-in-u-shaped-figures/tab03.png
    caption: "조건을 강조하는 강도를 1.5로 고정한 모델별 생성 지표"
    page: 6
    bbox_norm: [0.209, 0.2714, 0.7873, 0.3802]
    strategy: table-region
    curated: false
  - id: tab04
    label: Table 4
    kind: table
    file: assets/tian-2024-u-dits-downsample-tokens-in-u-shaped/tab04.png
    raw: raw/papers/tian-2024-u-dits-downsample-tokens-in-u-shaped-figures/tab04.png
    caption: "학습을 100만 스텝까지 연장한 두 U-DiT의 지표"
    page: 7
    bbox_norm: [0.2389, 0.0838, 0.7574, 0.2939]
    strategy: table-region
    curated: false
  - id: tab05
    label: Table 5
    kind: table
    file: assets/tian-2024-u-dits-downsample-tokens-in-u-shaped/tab05.png
    raw: raw/papers/tian-2024-u-dits-downsample-tokens-in-u-shaped-figures/tab05.png
    caption: "토큰을 나누기 전 합성곱과 우회 연결을 적용한 효과"
    page: 7
    bbox_norm: [0.199, 0.3456, 0.7973, 0.4419]
    strategy: table-region
    curated: false
  - id: tab06
    label: Table 6
    kind: table
    file: assets/tian-2024-u-dits-downsample-tokens-in-u-shaped/tab06.png
    raw: raw/papers/tian-2024-u-dits-downsample-tokens-in-u-shaped-figures/tab06.png
    caption: "토큰 분할과 위치 정보 등 구성 요소를 순서대로 추가한 결과"
    page: 8
    bbox_norm: [0.1691, 0.5638, 0.8273, 0.7169]
    strategy: table-region
    curated: false
---

## 한 줄 요약 (One-line Summary)

U-DiT는 Transformer 블록을 U자형으로 배치하고 각 블록에서 토큰을 네 묶음으로 나눠 한 묶음 안에서 비교하는 위치 쌍의 수를 줄인다.

## 1. 자료 정보 (Document Information)

Tian 외 연구진이 2024년 5월 4일 공개한 [arXiv 초판](https://arxiv.org/html/2405.02730v1)이다. ImageNet 256×256에서 이미지 생성 품질과 순전파 연산량을 비교했다.

## 2. 주요 기여 (Key Contributions)

DiT는 노이즈가 섞인 입력을 Transformer로 처리하는 생성 모델의 신경망이다. 저자들은 DiT의 블록을 유지하면서 해상도 변화와 블록 안의 토큰 처리 방식을 별도로 바꾸었다. 두 변경을 나누어 비교한 실험이 3절 표 1이다.

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

Latent는 이미지의 정보를 작은 격자에 압축한 표현이다. 3절 그림 3의 DiT-UNet은 32×32 격자에서 시작해 16×16과 8×8을 거쳐 다시 32×32로 돌아온다. 처음에 패치로 격자를 줄이지 않고 해상도마다 인코더의 출력을 디코더에 연결한다.

Self-attention은 각 토큰이 같은 입력에 속한 다른 토큰의 정보를 얼마나 반영할지 계산하는 연산이다. 저자들은 낮은 공간 주파수에 정보가 집중된다는 선행 분석에서 출발해 다음과 같이 비교 범위를 바꾼다.

1. 채널별 합성곱과 우회 연결을 거친 배열을 가로와 세로가 각각 절반인 네 배열로 재배치한다.
2. 각 배열에서 Q, K, V를 만들고 그 안에서만 attention을 계산한다.
3. 결과를 원래 위치에 맞춰 합친다. 전체 토큰 수와 채널 수가 유지된다.

토큰이 T개라면 비교할 쌍은 T²개에서 4 × (T/4)²개로 줄어든다. 4분의 1은 두 행렬 곱에 해당하는 비율이다. 다른 연산은 여전히 필요하다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

FID는 실제 이미지 집합과 생성 이미지 집합에서 뽑은 특징의 분포가 얼마나 떨어져 있는지 나타낸다. 낮을수록 두 분포가 가깝다. 표 1과 표 2는 모두 40만 스텝 학습 결과다.

| 비교 | 순전파 연산량 | FID |
|---|---|---|
| 표 1의 DiT-S/4 | 1.41 GFLOPs | 97.85 |
| DiT-UNet | 1.40 GFLOPs | 93.48 |
| DiT-UNet에 토큰 분할 추가 | 0.90 GFLOPs | 89.43 |
| 표 2의 DiT-XL/2 원 논문 값 | 118.64 GFLOPs | 19.47 |
| 저자들이 재현한 DiT-XL/2 | 118.68 GFLOPs | 20.05 |
| U-DiT-B | 22.22 GFLOPs | 16.64 |
| U-DiT-L | 85.00 GFLOPs | 10.08 |

표 3에서 classifier-free guidance 강도를 1.5로 고정하면 재현한 DiT-XL/2의 FID는 6.24, U-DiT-B는 4.26, U-DiT-L은 3.37이다. 이 방법은 조건을 제시한 예측과 비운 예측의 차이를 키운다. 표 4에서 학습을 100만 스텝까지 연장했을 때 U-DiT-B와 U-DiT-L의 FID는 각각 12.87과 7.54다.

표 5에서 위치만 재배치했을 때 FID는 96.15였다. 채널별 합성곱을 적용하면 89.87, 우회 연결도 사용하면 89.43이었다. 표 6에서 폭을 줄인 DiT-UNet의 FID는 107.00이었다. 토큰을 나눈 U-DiT-T에 추가 설계를 순서대로 적용하면 다음과 같이 달라진다.

| 누적 변경 | FID |
|---|---|
| 토큰 분할 | 89.43 |
| 코사인 유사도 | 86.96 |
| 2차원 회전 위치 임베딩 | 84.64 |
| 채널별 합성곱을 쓴 FFN | 79.30 |
| 가중치 재구성 | 75.71 |

## 5. 한계와 향후 과제 (Limitations and Future Work)

표 2의 U-DiT-B는 DiT-XL/2 순전파 연산량의 약 18.7%를 사용한다. 논문은 이를 약 6분의 1로 표현한다. 생성 시간이나 메모리 사용량이 같은 비율로 줄었다는 측정치는 없다. 표 1의 0.90 GFLOPs는 표 5와 표 6에서 0.91 GFLOPs로 적혀 있어 표별 표기를 유지했다.

## 6. 관련 연구 (Related Work)

[[llms/peebles-2022-scalable-diffusion-models-with-transformers|DiT 원 논문]]은 블록 안에서 토큰 수를 유지하면서 모델과 패치 크기를 바꾸었다. U-DiT의 표 1은 이 설계에서 블록의 배치와 토큰 조합을 바꾼 효과를 보여 준다.

## 7. 용어집 (Glossary)

| 용어 | 뜻 |
|---|---|
| DiT-UNet | 원래 DiT 블록을 세 해상도에 배치한 비교 모델 |
| U-DiT | U자형 구조에서 토큰을 나눠 attention을 계산하는 모델 계열 |
| DiT-UNet Slim | 토큰 분할을 적용한 모델과 비슷한 연산량이 되도록 규모를 줄인 비교 모델 |

## 8. 그림 후보 (Figure Candidates)

| id | page | caption | strategy | 추천 |
|---|---|---|---|---|
| fig01 | 2 | 40만 스텝에서 U-DiT와 기존 Transformer 계열의 연산량과 FID 비교 | caption-region | 보관 |
| fig02 | 2 | 학습 20만~80만 스텝 사이의 모델별 FID 변화 | caption-region | 보관 |
| fig03 | 3 | 단일 해상도 DiT에서 U자형 배치로 옮긴 뒤 attention 입력을 나누는 과정 | caption-region | ★ wiki 권장 (구조) |
| fig04 | 6 | 학습 횟수에 따라 U-DiT-B와 U-DiT-L이 생성한 이미지 변화 | caption-region | 보관 |
| fig05 | 8 | 100만 스텝 학습한 U-DiT-L의 동물과 사물 생성 예시 | caption-region | 보관 |
| tab01 | 4 | 단일 해상도와 U자형 배치, 토큰 분할을 차례로 비교한 소규모 실험 | table-region | 보관 |
| tab02 | 5 | 같은 40만 스텝을 학습한 DiT와 U-DiT의 크기별 지표 | table-region | 보관 |
| tab03 | 6 | 조건을 강조하는 강도를 1.5로 고정한 모델별 생성 지표 | table-region | 보관 |
| tab04 | 7 | 학습을 100만 스텝까지 연장한 두 U-DiT의 지표 | table-region | 보관 |
| tab05 | 7 | 토큰을 나누기 전 합성곱과 우회 연결을 적용한 효과 | table-region | 보관 |
| tab06 | 8 | 토큰 분할과 위치 정보 등 구성 요소를 순서대로 추가한 결과 | table-region | 보관 |
