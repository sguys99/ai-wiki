---
title: "[피지컬AI 7강] 비전-언어 모델 (VLM)"
type: video
year: 2026
category: llms
channel: "최용훈의 AI 강의실"
url: "https://www.youtube.com/watch?v=dQ6s6cmoA7U"
duration: PT1H14M16S
raw_path: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model.md
raw_filename: fairlab-2026-physical-ai-lecture-7-vision-language-model.md
source_collection: external
tags: [vlm, metric-learning, contrastive-learning, simclr, clip, vision-transformer]
figures:
  - id: fig01
    label: "Frame 03:40"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig01.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig01.png
    timestamp: "03:40"
    strategy: keyframe
    caption: "검은 개를 기준으로 흰 개를 양성 짝으로 묶는 상대 레이블"
    curated: true
  - id: fig02
    label: "Frame 06:20"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig02.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig02.png
    timestamp: "06:20"
    strategy: keyframe
    caption: "같은 장소의 사진과 한 장의 사진을 변형해 얻은 양성 짝"
    curated: true
  - id: fig03
    label: "Frame 10:20"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig03.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig03.png
    timestamp: "10:20"
    strategy: keyframe
    caption: "네 사진을 같은 인코더로 옮긴 뒤 두 임베딩 사이에서 재는 거리"
    curated: true
  - id: fig04
    label: "Frame 15:00"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig04.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig04.png
    timestamp: "15:00"
    strategy: keyframe
    caption: "쌍의 레이블에 따라 거리 제곱과 마진 벌점 중 하나를 선택하는 손실"
    curated: true
  - id: fig05
    label: "Frame 17:00"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig05.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig05.png
    timestamp: "17:00"
    strategy: keyframe
    caption: "기준점에서 양성까지와 음성까지의 제곱거리를 비교하는 triplet loss"
    curated: true
  - id: fig06
    label: "Frame 20:20"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig06.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig06.png
    timestamp: "20:20"
    strategy: keyframe
    caption: "기준 인물과 구별하기 쉬운 얼굴 및 혼동하기 쉬운 얼굴의 손실 차이"
    curated: true
  - id: fig07
    label: "Frame 25:40"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig07.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig07.png
    timestamp: "25:40"
    strategy: keyframe
    caption: "두 증강 이미지가 같은 인코더와 투영층을 거쳐 유사도 계산에 이르는 경로"
    curated: true
  - id: fig08
    label: "Frame 27:40"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig08.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig08.png
    timestamp: "27:40"
    strategy: keyframe
    caption: "개 사진 한 장에서 자르기와 색 변형 등으로 얻은 다양한 보기"
    curated: true
  - id: fig09
    label: "Frame 31:00"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig09.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig09.png
    timestamp: "31:00"
    strategy: keyframe
    caption: "원본 네 장에서 만든 보기 여덟 개 중 기준과 짝 하나 및 음성 여섯 개"
    curated: true
  - id: fig10
    label: "Frame 34:20"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig10.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig10.png
    timestamp: "34:20"
    strategy: keyframe
    caption: "자기 자신을 제외한 분모와 양방향 평균을 함께 제시한 SimCLR 손실"
    curated: true
  - id: fig11
    label: "Frame 40:20"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig11.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig11.png
    timestamp: "40:20"
    strategy: keyframe
    caption: "경마 사진의 표현을 고정해 분류층만 학습하는 경로와 전체를 조정하는 경로"
    curated: true
  - id: fig12
    label: "Frame 47:00"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig12.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig12.png
    timestamp: "47:00"
    strategy: keyframe
    caption: "이미지와 문장 쌍으로 학습한 두 인코더를 후보 범주 분류에 사용하는 과정"
    curated: true
  - id: fig13
    label: "Frame 51:40"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig13.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig13.png
    timestamp: "51:40"
    strategy: keyframe
    caption: "같은 행사 사진에 붙일 수 있는 캡션과 대체 텍스트 및 메타데이터"
    curated: true
  - id: fig14
    label: "Frame 55:00"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig14.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig14.png
    timestamp: "55:00"
    strategy: keyframe
    caption: "바나나 사진의 패치에 위치 정보를 더하고 첫 위치에서 읽는 이미지 벡터"
    curated: true
  - id: fig15
    label: "Frame 57:00"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig15.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig15.png
    timestamp: "57:00"
    strategy: keyframe
    caption: "바나나 설명 문장의 마지막 토큰 위치에서 읽는 텍스트 벡터"
    curated: true
  - id: fig16
    label: "Frame 57:40"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig16.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig16.png
    timestamp: "57:40"
    strategy: keyframe
    caption: "각 이미지의 원래 문장을 대각선에 표시한 학습 목표 행렬"
    curated: true
  - id: fig17
    label: "Frame 01:00:20"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig17.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig17.png
    timestamp: "01:00:20"
    strategy: keyframe
    caption: "첫 이미지의 행과 첫 문장의 열에 각각 적용하는 두 교차 엔트로피"
    curated: true
  - id: fig18
    label: "Frame 01:02:20"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig18.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig18.png
    timestamp: "01:02:20"
    strategy: keyframe
    caption: "후보 범주 열 개의 문장 벡터와 새로운 사진 한 장을 비교하는 분류"
    curated: true
  - id: fig19
    label: "Frame 01:05:00"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig19.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig19.png
    timestamp: "01:05:00"
    strategy: keyframe
    caption: "한 범주의 프롬프트별 벡터를 평균하는 방법과 ImageNet 정확도 변화"
    curated: true
  - id: fig20
    label: "Frame 01:07:40"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig20.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig20.png
    timestamp: "01:07:40"
    strategy: keyframe
    caption: "이미지 인코더 여덟 종과 배치 크기 및 대형 ResNet의 학습 자원"
    curated: true
  - id: fig21
    label: "Frame 01:09:00"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig21.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig21.png
    timestamp: "01:09:00"
    strategy: keyframe
    caption: "데이터셋별로 비교한 zero-shot CLIP과 ResNet-50 선형 분류기의 점수 차이"
    curated: true
  - id: fig22
    label: "Frame 01:11:00"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig22.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig22.png
    timestamp: "01:11:00"
    strategy: keyframe
    caption: "바나나 예시와 함께 비교한 ImageNet 및 다섯 변형 데이터셋의 정확도"
    curated: true
  - id: fig23
    label: "Frame 01:12:20"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig23.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig23.png
    timestamp: "01:12:20"
    strategy: keyframe
    caption: "이미지별 후보 설명의 순위와 항공기 사진에서 엇갈린 정답과 예측"
    curated: true
  - id: fig24
    label: "Frame 01:13:00"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig24.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig24.png
    timestamp: "01:13:00"
    strategy: keyframe
    caption: "공유 공간 검색에서 문장 생성과 물체 위치 연결로 확장되는 모델 계열"
    curated: true
  - id: fig25
    label: "Frame 01:13:40"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig25.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-7-vision-language-model-figures/fig25.png
    timestamp: "01:13:40"
    strategy: keyframe
    caption: "ViT-B/32로 후보 문장과 사진의 유사도를 계산하는 실습의 입출력"
    curated: true
---

## 한 줄 요약 (One-line Summary)

사진 두 장의 거리 학습에서 출발해 SimCLR의 증강 뷰와 CLIP의 이미지 및 문장 쌍을 비교하고, 같은 대조 학습 원리가 어떻게 zero-shot 분류에 쓰이는지 설명하는 강의다.

## 1. 자료 정보 (Document Information)

최용훈의 AI 강의실이 2026년 3월 25일 공개한 피지컬AI 7강이다. 영상 길이는 1시간 14분 16초다. 한국어 자동 자막은 시각별로 보존했고, 손실의 기호와 평가 수치는 강의 슬라이드로 확인했다. 함께 제공된 개인 필기 「VLM」에서 짝 번호, 분모의 범위, 투영층의 쓰임, 행과 열을 따라 읽는 방향을 대조했다. [강의 영상](https://www.youtube.com/watch?v=dQ6s6cmoA7U) / [강의 필기](https://app.notion.com/p/kmyu99/VLM-3d76150bf13c80f6b657ed36135a4858)

## 2. 주요 기여 (Key Contributions)

| 단계 | 정답을 얻는 방법 | 모델이 배워야 하는 관계 |
|---|---|---|
| 두 사진의 거리 | 정해진 기준에 맞는 쌍에 1, 다른 쌍에 0을 붙인다 | 양성 사이의 거리는 줄이고 음성은 마진 이상 떨어뜨린다 |
| 기준 사진과 두 후보 | 기준과 같은 범주의 양성, 다른 범주의 음성을 고른다 | 음성까지의 제곱거리가 양성까지의 제곱거리보다 마진 이상 커야 한다 |
| SimCLR | 같은 원본에서 만든 두 뷰를 짝짓는다 | 한 뷰에서 배치의 다른 뷰 중 같은 원본의 짝을 찾는다 |
| CLIP | 웹에서 이미지와 함께 나타난 문장을 짝짓는다 | 이미지에서 원래 문장을, 문장에서 원래 이미지를 찾는다 |

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

### 상대 레이블과 임베딩 거리

Metric learning은 입력 사이의 의미 있는 관계를 벡터 사이의 거리에 반영하도록 인코더를 학습하는 방법이다. 같은 장소와 시간대의 사진, 좌우 반전이나 자르기로 바꾼 사진은 양성 짝을 만들 수 있는 예다. 학습된 벡터는 군집화, 검색, 순위 매기기, 추천 등에 쓸 수 있다. 유클리드 거리는 좌표 차이의 길이를 재고, 코사인 거리는 정규화한 내적을 1에서 뺀다.

쌍 번호 $i$에 대해 양성이면 거리 $D_i$의 제곱이, 음성이면 마진 $\alpha$에 못 미친 거리의 제곱이 손실이다. Triplet loss는 기준에서 양성까지의 제곱거리에서 음성까지의 제곱거리를 빼고 마진을 더한 뒤 양수 부분만 남긴다. 쉬운 음성만 뽑으면 벌점이 이미 0인 경우가 많다. 강의는 비슷하게 생긴 다른 인물 사진으로 여전히 구분할 필요가 있는 음성의 예를 든다.

### 이미지 안에서 짝을 찾는 학습

SimCLR은 같은 원본의 두 증강 이미지에 가중치를 공유하는 인코더 $f$와 투영층 $g$를 적용한다. $h=f(x)$가 다른 과제에 넘길 표현이고 $z=g(h)$가 학습용 유사도를 잴 벡터다. 원본 $N$장의 뷰 ${2N}$개에서 기준 하나당 정답 1개, 음성 ${2N-2}$개를 얻는다. 큰 배치에는 구분하기 어려운 음성이 포함될 기회가 늘어난다.

InfoNCE는 정답 짝의 지수 가중치를 자기 자신을 제외한 모든 후보의 지수 가중치 합으로 나누고 음의 로그를 취한다. 유사도는 코사인 값이며 양수인 온도로 나눈 뒤 지수함수를 적용한다. 양성 쌍의 양쪽을 각각 기준으로 삼아 ${2N}$번의 손실을 평균한다. 후속 과제에서는 한 사진의 $h$를 사용한다. 인코더를 고정한 선형 분류층은 표현 평가에, 인코더까지 갱신하는 fine-tuning은 과제 적응에 쓴다.

### 이미지와 문장 사이에서 짝을 찾는 학습

CLIP은 약 4억 개 웹 이미지와 텍스트 쌍을 활용한다. 캡션과 대체 텍스트, 메타데이터, 주변 글은 짝의 단서다. 이미지 쪽에는 ResNet 또는 ViT를 쓰고, ViT 예시에서는 패치와 위치 정보를 입력해 첫 CLS 자리의 출력을 읽는다. 텍스트 쪽은 BPE와 인과적 Transformer를 쓰고 마지막 EOS 자리의 출력으로 문장을 대표한다. 두 출력은 같은 차원의 공간에서 비교할 수 있다.

각 배치에서 이미지와 문장의 코사인 유사도 행렬을 계산한다. 같은 번호의 이미지와 문장이 정답이다. 행을 고정하면 해당 사진의 문장, 열을 고정하면 해당 문장의 사진을 찾는다. 슬라이드의 손실은 두 방향의 음의 로그를 더한 뒤 쌍 수로 나눈다. 추론 시에는 범주 이름을 넣은 문장들을 미리 인코딩하고 사진과 코사인 유사도가 가장 높은 후보를 고른다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

| 항목 | 강의가 제시한 결과 |
|---|---|
| 모델과 학습 자원 | 이미지 인코더는 ResNet 다섯 종과 ViT 세 종을 비교했다. 배치는 32,768쌍, 텍스트 컨텍스트는 77토큰이다. RN50×64에 V100 GPU 592개와 18일이 들었고 최고의 zero-shot 설정으로 ViT-L/14를 소개한다 |
| 프롬프트 | ImageNet top-1에서 문장 틀 적용으로 1.3%p, 클래스당 약 80개 문맥 프롬프트 사용 설정에서 3.5%p 개선을 소개한다. 앙상블은 텍스트 벡터를 평균한다 |
| 과제별 비교 | zero-shot CLIP은 ResNet-50의 선형 분류기보다 16개 데이터셋에서 앞섰다. StanfordCars는 +28.9%p, Kinetics700은 +14.5%p, EuroSAT은 −37.1%p다 |
| 평가 분포 변화 | ResNet-101과 CLIP은 ImageNet에서 각각 76.2%다. ImageNetV2는 64.3%와 70.1%, ImageNet-R은 37.7%와 88.9%, ObjectNet은 32.6%와 72.3%, ImageNet Sketch는 25.2%와 60.2%, ImageNet-A는 2.7%와 77.1%다 |
| 후보 문장 검색 | 캥거루는 정답이 102개 중 1위였다. Boeing 717 사진에서는 정답이 100개 중 2위이고 MD-90이 1위다 |

## 5. 한계와 향후 과제 (Limitations and Future Work)

쌍마다 별도로 주는 마진은 여러 후보 간의 상대 순위를 직접 학습하기 어렵다. 세 샘플 묶음을 쓰면 상대 거리를 비교할 수 있지만 쉬운 묶음만 고를 때는 학습 신호가 사라진다. SimCLR에서 다른 원본을 음성으로 간주하는 규칙도 두 원본의 의미가 반드시 다름을 보장하지 않는다.

CLIP의 웹 학습은 대규모 짝을 확보하는 데 유리하지만 의료 영상이나 위성 영상에서 전이 성능이 낮은 사례가 있다. 강의는 전문 도메인에 맞춘 fine-tuning을 언급한다. 후속 모델의 예로는 SigLIP의 쌍별 손실, BLIP-2의 언어 모델 연결, Florence-2의 물체 위치 연결을 소개한다.

## 6. 관련 연구 (Related Work)

- Ting Chen 등의 SimCLR 연구는 증강 뷰, 공유 인코더, 학습용 투영층을 사용한다. 강의는 InfoNCE의 앞선 연구로 Aaron van den Oord 등의 2018년 연구를 별도 소개한다.
- Alec Radford 등의 CLIP 연구는 이미지와 문장의 대응을 학습해 새 범주를 프롬프트로 지정할 수 있게 했다.
- [[llms/fairlab-2026-physical-ai-lecture-6-transformer-2|같은 과정의 6강]]은 ViT의 패치 입력과 마스크가 있는 Transformer의 기초를 다룬다.

## 7. 용어집 (Glossary)

| 용어 | 이 강의에서의 뜻 |
|---|---|
| 마진 | 음성에 요구하는 최소 거리 또는 두 제곱거리 사이에 요구하는 최소 차이 |
| Hard negative | 모델이 현재 양성과 혼동하는 음성 샘플 |
| 투영층 | SimCLR에서 학습용 유사도를 계산할 공간으로 표현을 옮기는 층 |
| InfoNCE | 후보 중 실제 짝이 차지하는 확률의 음의 로그를 줄이는 대조 손실 |
| 공유 임베딩 공간 | 이미지와 텍스트를 같은 유사도 기준으로 비교하는 벡터 공간 |
| Linear probe | 인코더를 고정하고 선형 분류층만 학습하는 표현 평가 |

## 8. 그림 후보 (Figure Candidates)

| id | 시각 | 화면 내용 | strategy | 추천 |
|---|---|---|---|---|
| fig01 | 03:40 | 검은 개를 기준으로 흰 개를 양성 짝으로 묶는 상대 레이블 | keyframe | 위키 수록 |
| fig02 | 06:20 | 같은 장소의 사진과 한 장의 사진을 변형해 얻은 양성 짝 | keyframe | 위키 수록 |
| fig03 | 10:20 | 네 사진을 같은 인코더로 옮긴 뒤 두 임베딩 사이에서 재는 거리 | keyframe | 위키 수록 |
| fig04 | 15:00 | 쌍의 레이블에 따라 거리 제곱과 마진 벌점 중 하나를 선택하는 손실 | keyframe | 위키 수록 |
| fig05 | 17:00 | 기준점에서 양성까지와 음성까지의 제곱거리를 비교하는 triplet loss | keyframe | 위키 수록 |
| fig06 | 20:20 | 기준 인물과 구별하기 쉬운 얼굴 및 혼동하기 쉬운 얼굴의 손실 차이 | keyframe | 위키 수록 |
| fig07 | 25:40 | 두 증강 이미지가 같은 인코더와 투영층을 거쳐 유사도 계산에 이르는 경로 | keyframe | 위키 수록 |
| fig08 | 27:40 | 개 사진 한 장에서 자르기와 색 변형 등으로 얻은 다양한 보기 | keyframe | 위키 수록 |
| fig09 | 31:00 | 원본 네 장에서 만든 보기 여덟 개 중 기준과 짝 하나 및 음성 여섯 개 | keyframe | 위키 수록 |
| fig10 | 34:20 | 자기 자신을 제외한 분모와 양방향 평균을 함께 제시한 SimCLR 손실 | keyframe | 위키 수록 |
| fig11 | 40:20 | 경마 사진의 표현을 고정해 분류층만 학습하는 경로와 전체를 조정하는 경로 | keyframe | 위키 수록 |
| fig12 | 47:00 | 이미지와 문장 쌍으로 학습한 두 인코더를 후보 범주 분류에 사용하는 과정 | keyframe | 위키 수록 |
| fig13 | 51:40 | 같은 행사 사진에 붙일 수 있는 캡션과 대체 텍스트 및 메타데이터 | keyframe | 위키 수록 |
| fig14 | 55:00 | 바나나 사진의 패치에 위치 정보를 더하고 첫 위치에서 읽는 이미지 벡터 | keyframe | 위키 수록 |
| fig15 | 57:00 | 바나나 설명 문장의 마지막 토큰 위치에서 읽는 텍스트 벡터 | keyframe | 위키 수록 |
| fig16 | 57:40 | 각 이미지의 원래 문장을 대각선에 표시한 학습 목표 행렬 | keyframe | 위키 수록 |
| fig17 | 01:00:20 | 첫 이미지의 행과 첫 문장의 열에 각각 적용하는 두 교차 엔트로피 | keyframe | 위키 수록 |
| fig18 | 01:02:20 | 후보 범주 열 개의 문장 벡터와 새로운 사진 한 장을 비교하는 분류 | keyframe | 위키 수록 |
| fig19 | 01:05:00 | 한 범주의 프롬프트별 벡터를 평균하는 방법과 ImageNet 정확도 변화 | keyframe | 위키 수록 |
| fig20 | 01:07:40 | 이미지 인코더 여덟 종과 배치 크기 및 대형 ResNet의 학습 자원 | keyframe | 위키 수록 |
| fig21 | 01:09:00 | 데이터셋별로 비교한 zero-shot CLIP과 ResNet-50 선형 분류기의 점수 차이 | keyframe | 위키 수록 |
| fig22 | 01:11:00 | 바나나 예시와 함께 비교한 ImageNet 및 다섯 변형 데이터셋의 정확도 | keyframe | 위키 수록 |
| fig23 | 01:12:20 | 이미지별 후보 설명의 순위와 항공기 사진에서 엇갈린 정답과 예측 | keyframe | 위키 수록 |
| fig24 | 01:13:00 | 공유 공간 검색에서 문장 생성과 물체 위치 연결로 확장되는 모델 계열 | keyframe | 위키 수록 |
| fig25 | 01:13:40 | ViT-B/32로 후보 문장과 사진의 유사도를 계산하는 실습의 입출력 | keyframe | 위키 수록 |
