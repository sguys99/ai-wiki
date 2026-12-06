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
source: fairlab-2026-physical-ai-lecture-7-vision-language-model.md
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

## 요약

검은 개 사진을 하나 골라 흰 개, 고양이, 사람 사진과 비교한다. 털 색깔만 보면 흰 개가 검은 개와 꽤 달라 보인다. 그래도 개를 찾는 과제라면 두 개 사진이 가장 가까워야 한다. **무엇을 가깝게 놓을지**를 학습 데이터로 정하고, 그 관계가 벡터 사이의 거리에 나타나도록 인코더를 학습하는 것이 metric learning이다.

강의 후반의 CLIP은 이 문제에서 짝의 한쪽을 문장으로 바꾼다. 바나나 사진이 다른 바나나 사진과 닮았는지를 넘어, 그 사진과 “yellow bunch of bananas”라는 설명이 얼마나 잘 맞는지를 계산한다. 사진과 문장이 같은 공간의 점이 되면 처음 보는 사진도 후보 문장들과 비교해 분류할 수 있다.

| 영상에서 다시 볼 부분 | 계산할 때 확인할 질문 |
|---|---|
| [두 임베딩의 거리](https://www.youtube.com/watch?v=dQ6s6cmoA7U&t=420s) | 차이 벡터의 길이를 재는가, 두 벡터의 방향을 비교하는가? |
| [쌍의 손실](https://www.youtube.com/watch?v=dQ6s6cmoA7U&t=660s)과 [세 샘플의 손실](https://www.youtube.com/watch?v=dQ6s6cmoA7U&t=1020s) | 마진은 거리 자체에 붙는가, 두 제곱거리의 차이에 붙는가? |
| [SimCLR의 배치와 손실](https://www.youtube.com/watch?v=dQ6s6cmoA7U&t=1860s) | 후보에서 자기 자신을 제외하면 몇 개가 남는가? |
| [CLIP의 두 인코더](https://www.youtube.com/watch?v=dQ6s6cmoA7U&t=2820s)와 [양방향 손실](https://www.youtube.com/watch?v=dQ6s6cmoA7U&t=3620s) | 같은 대각선 칸을 행에서 볼 때와 열에서 볼 때 무엇이 달라지는가? |
| [분류와 프롬프트](https://www.youtube.com/watch?v=dQ6s6cmoA7U&t=3700s), [평가 결과](https://www.youtube.com/watch?v=dQ6s6cmoA7U&t=4140s) | 새 과제의 레이블을 학습할 때와 후보 문장으로만 줄 때 결과가 어떻게 다른가? |

이하의 작은 수치 예제는 강의의 수식에 값을 대입한 설명용 계산이다. 실험 결과는 뒤의 표에 강의 화면 수치로 따로 제시한다.

## 사진에 이름을 붙이는 대신 짝을 만드는 방법

분류 데이터에서는 사진 한 장마다 ‘개’나 ‘고양이’ 같은 이름을 붙인다. 상대 레이블은 두 사진을 함께 보고 주어진 기준에서 서로 맞는지만 표시한다. 동물의 종을 구분한다면 검은 개와 흰 개가 양성 짝이고, 검은 개와 고양이는 음성 짝이다. 동물과 사람을 나누는 과제에서는 같은 개와 고양이가 양성 짝이 될 수 있다. 어느 관계를 정답으로 삼는지에 따라 학습할 거리도 달라진다.

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig01.png]]
*그림 1. 검은 개를 기준으로 흰 개를 양성 짝으로 묶는 상대 레이블 (03:40)*

양성 짝을 얻는 데에는 사진이 만들어진 경위를 활용할 수 있다. 강의의 백악관 예시에서는 같은 장소에서 비슷한 시간에 찍은 사진을 묶는다. 건물 외부와 실내는 픽셀 색깔이 상당히 다른데도 같은 방문을 담은 사진이다. 한편 사진이 한 장뿐이어도 좌우를 뒤집거나 일부를 가리거나 색을 바꾸어 같은 대상을 담은 두 장을 만들 수 있다.

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig02.png]]
*그림 2. 같은 장소의 사진과 한 장의 사진을 변형해 얻은 양성 짝 (06:20)*

양성으로 지정한 짝 이외의 사진을 음성 후보로 쓰면 일일이 다른 대상을 찾을 수고가 줄어든다. 다만 ‘다른 원본에서 뽑았다’는 것과 ‘실제로 의미가 다르다’는 것은 서로 다른 조건이다. 예를 들어 서로 다른 사람이 찍은 두 개 사진도 원본 기준으로는 음성 후보가 된다. 어떤 차이를 구별해야 하는지는 짝을 만드는 규칙에서 결정된다.

## 임베딩에서 거리를 재는 두 가지 방법

인코더 $f$는 이미지 $x$를 숫자 벡터 $z=f(x)$로 바꾼다. 이 벡터가 임베딩이다. 같은 인코더로 흰 개 사진과 검은 개 사진을 각각 변환한 뒤에야 두 벡터의 거리를 잰다. 따라서 학습으로 달라지는 것은 사진의 픽셀이 아니라, 사진을 어느 좌표로 보내는가를 결정하는 $f$의 가중치다.

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig03.png]]
*그림 3. 네 사진을 같은 인코더로 옮긴 뒤 두 임베딩 사이에서 재는 거리 (10:20)*

두 임베딩을 $u$와 $v$라고 하자. 유클리드 거리는 두 점을 잇는 선분의 길이다. 같은 위치의 성분끼리 뺀 뒤 제곱해서 더하고 마지막에 제곱근을 취한다. 아래 식에서 $r$은 벡터의 성분 번호, $d$는 성분 수다.

$$
D_{\mathrm E}(u,v)=\lVert u-v\rVert_2
=\sqrt{\sum_{r=1}^{d}(u_r-v_r)^2}.
$$

코사인 유사도는 두 벡터가 향하는 방향을 비교한다. 분자의 내적은 같은 위치의 성분끼리 곱해 더한 값이다. 분모로 두 벡터의 길이를 나누면 크기의 영향이 사라진다. 길이가 0이 아닌 벡터에서 같은 방향의 유사도는 1, 직각이면 0, 정반대면 −1이다. 강의 앞부분의 **코사인 거리**는 이 유사도를 1에서 뺀 값이고, 뒷부분의 SimCLR과 CLIP은 유사도 자체가 큰 후보를 선호한다.

$$
s(u,v)=\frac{u^\top v}{\lVert u\rVert_2\lVert v\rVert_2},
\qquad D_{\cos}(u,v)=1-s(u,v).
$$

예를 들어 $u=(1,0)$, $v=(2,0)$이면 유클리드 거리는 1이다. 두 벡터가 같은 방향을 향하므로 코사인 유사도는 ${2/(1\times2)=1}$, 코사인 거리는 0이다. 반대로 $w=(0,1)$은 $u$와 길이가 같지만 직각이다. 이때 유클리드 거리는 $\sqrt{2}$, 코사인 유사도는 0, 코사인 거리는 1이다. 거리가 작아지는 것과 유사도가 커지는 것을 구별하면 뒤의 손실식에서 부호를 읽기 쉽다.

## 두 장에서 세 장으로 늘어날 때 마진의 의미

### 쌍 하나의 거리로 매기는 벌점

두 장을 비교하는 contrastive loss에서는 $i$가 **쌍 번호**다. $D_i$는 그 쌍에 들어 있는 두 임베딩의 거리다. $y_i=1$이면 양성, $y_i=0$이면 음성이고, $\alpha>0$는 음성 쌍이 떨어져 있어야 할 최소 거리다. $N$개의 쌍에 대한 강의 식은 다음과 같다.

$$
\mathcal L_{\mathrm{pair}}=\frac{1}{N}\sum_{i=1}^N
\left[y_i D_i^2+(1-y_i)\max(0,\alpha-D_i)^2\right].
$$

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig04.png]]
*그림 4. 쌍의 레이블에 따라 거리 제곱과 마진 벌점 중 하나를 선택하는 손실 (15:00)*

한 쌍의 레이블을 대입하면 두 항 중 하나만 남는다. 양성이면 $D_i^2$이므로 거리가 절반이 될 때 벌점은 4분의 1이 된다. 음성이면 먼저 $\alpha-D_i$로 부족한 거리를 구한 뒤, 0보다 큰 부분만 남겨 제곱한다. 음성 쌍을 이미 충분히 떼어 놓았으면 더 멀리 보내도 그 쌍의 벌점은 줄지 않는다.

| 설명용 예제, 마진 2 | 거리 | 한 쌍의 벌점 |
|---|---:|---|
| 양성 쌍 | 0.5 | ${0.5^2=0.25}$ |
| 아직 너무 가까운 음성 쌍 | 0.5 | $(2-0.5)^2=2.25$ |
| 마진을 넘은 음성 쌍 | 3 | $\max(0,2-3)^2=0$ |

세 쌍이 한 배치를 이루면 손실은 $(0.25+2.25+0)/3\approx0.833$이다. 이 값은 각 쌍이 자기 조건을 얼마나 어겼는지의 평균이다. 특정 사진에서 볼 때 양성과 음성 중 어느 쪽이 얼마나 더 가까워야 하는지를 한 항 안에서 비교하려면 기준 사진을 공유해야 한다.

### 같은 기준 사진에서 두 제곱거리 비교하기

Triplet loss는 기준 사진(anchor) $A$, 기준과 짝인 양성 $P$, 구분할 음성 $M$을 함께 뽑는다. 슬라이드는 음성의 위첨자로 $N$을 쓴다. 여기서는 묶음 수 $N$과 구별하기 위해 음성 사진만 $M$으로 적는다. 아래의 $d_{AP}$와 $d_{AM}$은 각각 기준에서 양성 및 음성까지의 유클리드 거리다.

$$
d_{AP}=\lVert f(A)-f(P)\rVert_2,\quad
d_{AM}=\lVert f(A)-f(M)\rVert_2,\quad
\ell=[d_{AP}^2-d_{AM}^2+\alpha]_+ .
$$

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig05.png]]
*그림 5. 기준점에서 양성까지와 음성까지의 제곱거리를 비교하는 triplet loss (17:00)*

대괄호 아래의 $+$는 $[q]_+=\max(0,q)$라는 뜻이다. 손실이 0이 되는 조건을 다시 쓰면 $d_{AM}^2\ge d_{AP}^2+\alpha$다. 쌍 손실과 같은 마진 기호를 쓰지만 여기서 마진은 **두 제곱거리 사이에 필요한 차이**다. 강의의 전체 손실은 각 세 샘플 묶음에서 얻은 $\ell$을 더한 값이다.

예를 들어 $\alpha=1$, 양성까지의 제곱거리가 1, 음성까지의 제곱거리가 1.4라면 양성이 더 가깝기는 하다. 그러나 차이는 0.4뿐이므로 $[1-1.4+1]_+=0.6$의 벌점이 남는다. 같은 양성에 대해 음성까지의 제곱거리가 3이면 $[1-3+1]_+=0$이다. 이미 조건을 만족한 묶음에서는 가중치를 조정할 신호가 사라진다.

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig06.png]]
*그림 6. 기준 인물과 구별하기 쉬운 얼굴 및 혼동하기 쉬운 얼굴의 손실 차이 (20:20)*

강의의 얼굴 예시에서 기준 인물과 쉽게 구별되는 얼굴만 계속 고르면 대부분의 묶음이 두 번째 계산처럼 된다. Hard negative mining은 다른 대상이지만 현재 모델이 비슷하게 보는 샘플을 골라 학습에 쓰는 방법이다. SimCLR은 한 번에 많은 사진을 비교해, 별도로 어려운 짝을 하나씩 고르지 않아도 경쟁 후보에 비슷한 사진이 들어올 기회를 늘린다.

## SimCLR에서 원본 한 장이 학습 문제 두 개가 되는 과정

### 인코더는 공유하고 학습용 출력은 따로 둔다

SimCLR은 사진의 클래스 이름 없이 시각 표현을 학습한다. 예를 들어 원본 개 사진을 한 번은 잘라서 확대하고 한 번은 색을 바꾸면 서로 다른 두 입력이 생긴다. 이처럼 같은 원본에서 얻은 입력 하나를 뷰(view)라고 한다. 두 뷰의 공통점은 같은 원본에서 왔다는 사실이다. 증강 과정이 어떤 두 뷰를 맞혀야 하는지 알려 주므로 자기지도학습이 가능하다.

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig07.png]]
*그림 7. 두 증강 이미지가 같은 인코더와 투영층을 거쳐 유사도 계산에 이르는 경로 (25:40)*

두 입력을 $x_i,x_j$라고 하자. 그림에서 위아래로 그려진 두 $f$는 같은 가중치를 쓴다. 두 $g$도 마찬가지다. 한 뷰를 따라가면 인코더가 $h_i=f(x_i)$를 만들고 투영층이 다시 $z_i=g(h_i)$를 만든다. 다른 뷰에도 동일한 연산을 적용하고, 손실은 $z_i$와 $z_j$의 유사도에서 계산한다.

$g$를 따로 두면 손실에 직접 맞추는 벡터와 다음 과제에 넘길 표현을 구분할 수 있다. 강의는 $h$에서 바로 비교하는 것보다 $g$를 거쳐 비교했을 때 후속 과제에 더 좋은 표현을 얻었다는 SimCLR의 관찰을 소개한다. 학습 중에는 손실 신호가 $g$를 거쳐 $f$까지 전달되고, 학습 후 새 사진의 표현이 필요할 때는 $f$의 출력 $h$를 읽는다.

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig08.png]]
*그림 8. 개 사진 한 장에서 자르기와 색 변형 등으로 얻은 다양한 보기 (27:40)*

그림의 원본은 변형의 출발점이다. 학습할 때 비교하는 둘은 각각 변형을 적용해 얻은 뷰다. 한쪽에서 배경이 잘리고 다른 쪽에서 색이 사라져도 짝을 찾으려면, 인코더는 두 입력에 공통으로 남은 형태 같은 단서를 이용해야 한다. 좌우 반전, 자르기, 색 변형이 같은 사진을 단순히 복제하는 것보다 어려운 문제를 만드는 이유다.

### 배치에서 기준 하나와 경쟁할 후보 세기

원본 $N$장마다 뷰 두 개를 만들면 배치에는 ${2N}$개가 있다. 그중 뷰 하나를 기준으로 고정하면 자기 자신을 뺀 ${2N-1}$개가 후보다. 이 가운데 같은 원본에서 온 짝은 하나이고, 나머지 ${2N-2}$개는 다른 원본에서 왔다.

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig09.png]]
*그림 9. 원본 네 장에서 만든 보기 여덟 개 중 기준과 짝 하나 및 음성 여섯 개 (31:00)*

강의 그림은 개 사진을 포함한 원본 4장으로 이 계산을 보여 준다. 뷰는 8개, 첫 번째 개 사진에서 출발한 기준이 볼 후보는 7개다. 회색으로 변형된 같은 개 사진이 정답 1개이고, 나머지 세 원본에서 각각 두 장씩 나온 뷰 6개가 경쟁한다. 그림에서 파란 선은 정답을, 빨간 선은 경쟁 후보를 가리킨다.

여기서 큰 배치가 왜 필요한지도 보인다. 강의에서 예로 든 원본 약 8,000장의 배치라면 각 기준 뷰는 약 1만 6,000개의 후보와 만난다. 비슷한 음성 후보가 높은 점수를 얻으면 자연히 손실에 크게 기여한다. 배치를 키우는 일은 어려운 후보를 만날 기회를 늘리는 방법이고, 원본이 다른 모든 사진의 의미가 다르다는 보장은 없다.

### 분모에 양성이 포함되는 이유

두 뷰 $i,j$의 점수 $s_{ij}$는 투영층 출력의 코사인 유사도다. $\tau$는 양수인 온도다. 유사도를 온도로 나눈 뒤 지수함수를 취하면 음수 점수까지 모두 양의 가중치로 바뀐다. 슬라이드의 0.37과 2.72는 $s\in[-1,1]$일 때 $e^s$의 양 끝값이다. 실제 손실의 가중치 $e^{s/\tau}$의 범위는 온도에 따라 달라진다.

$$
p(j\mid i)=\frac{\exp(s_{ij}/\tau)}
{\displaystyle\sum_{\substack{k=1\\k\ne i}}^{2N}\exp(s_{ik}/\tau)},
\qquad \ell(i,j)=-\log p(j\mid i).
$$

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig10.png]]
*그림 10. 자기 자신을 제외한 분모와 양방향 평균을 함께 제시한 SimCLR 손실 (34:20)*

1. **분자**는 기준 $i$와 정답 짝 $j$의 가중치다. 정답이 후보 가운데 얼마나 큰 몫을 차지하는지를 알고 싶다.
2. **분모**는 선택 가능한 모든 후보의 가중치를 더한 값이다. $j$도 후보이므로 정답 가중치를 여기에 한 번 포함한다. $i$ 자신은 같은 벡터와의 자명한 비교라서 제외한다.
3. **음의 로그**는 정답의 몫을 벌점으로 바꾼다. 정답 확률이 1에 가까워지면 벌점이 0에 가까워진다. 정답과 비슷하게 보인 음성이 높은 가중치를 차지하면 분모가 커지고 벌점이 증가한다.

작은 배치로 계산해 보자. 원본이 2장이면 뷰는 4개다. 1번의 정답이 2번이고, 1번에서 본 2, 3, 4번의 유사도를 각각 ${1,0,-1}$로 둔다. $\tau=1$이면 후보 가중치는 약 ${2.718,1,0.368}$이다. 정답 확률은 ${2.718/(2.718+1+0.368)\approx0.665}$, 손실은 $-\log(0.665)\approx0.408$이다. 이제 3번의 유사도만 0에서 1로 높이면 정답은 그대로인데도 확률은 약 0.468, 손실은 약 0.759가 된다. 헷갈리는 음성이 학습 신호를 만드는 과정이다.

온도는 점수 차이의 효과를 조절한다. 같은 두 후보의 유사도가 1과 0이면 두 가중치의 비는 $\exp(1/\tau)$다. 온도가 1일 때 약 2.72배, 0.5일 때 약 7.39배다. 따라서 온도를 내리면 높은 점수를 준 후보의 영향이 커진다. 그 후보가 정답인지 음성인지에 따라 정답 확률이 달라진다.

### 순서를 바꾼 손실까지 평균하기

그림에서 양성 뷰를 $(1,2),(3,4),\ldots$ 순으로 배치하는 것은 정답 인덱스를 쉽게 쓰기 위한 약속이다. 저장 순서가 이웃이라서 임베딩 사이의 거리가 저절로 가까워지는 것은 아니다. 첫 번째 원본은 1번에서 2번을 찾는 문제와 2번에서 1번을 찾는 문제를 하나씩 만든다.

$$
\mathcal L_{\mathrm{SimCLR}}=
\frac{1}{2N}\sum_{m=1}^{N}
\big[\ell(2m-1,2m)+\ell(2m,2m-1)\big].
$$

코사인 유사도는 대칭이어서 $s_{12}=s_{21}$이다. 하지만 1번이 다른 뷰들과 얼마나 비슷한지와 2번이 그 뷰들과 얼마나 비슷한지는 다를 수 있다. 분모가 달라질 수 있으므로 두 손실을 모두 센다. 원본 하나에서 두 문제가 나오고, $N$장 전체에서 나온 ${2N}$개의 손실을 평균한다.

### 학습한 표현을 분류에 쓰는 방법

새 경마 사진 한 장의 표현은 $h=f(x)$ 한 번으로 얻는다. 여기에 분류층 $W$를 붙이면 클래스별 점수를 낼 수 있다. 예를 들어 $h$가 길이 $d$인 열벡터이고 클래스가 10개라면 $W$의 크기는 ${10\times d}$다. 행 하나가 클래스 하나에 대응하고, $Wh$에는 점수 10개가 들어 있다.

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig11.png]]
*그림 11. 경마 사진의 표현을 고정해 분류층만 학습하는 경로와 전체를 조정하는 경로 (40:20)*

| 사용 목적 | 학습할 부분 | 결과를 읽는 법 |
|---|---|---|
| 표현의 품질 평가 | $f$를 고정하고 레이블이 있는 예제로 선형 분류층 $W$만 학습한다 | 단순한 분류층으로도 잘 구분되면 $h$에 이미 클래스 구별에 쓸 정보가 담겨 있다. 이를 linear probe라고 한다 |
| 새 과제의 성능 개선 | $W$와 $f$를 함께 fine-tuning한다 | 과제의 오차가 인코더까지 전달된다. 강의는 이미 배운 표현을 지나치게 바꾸지 않도록 작은 학습률과 짧은 학습 기간을 예로 든다 |

SimCLR에서 개의 두 사진을 연결해 준 단서는 ‘같은 원본’이었다. 이제 짝의 한쪽을 “개가 뛰고 있다”라는 문장으로 바꾸면 색이나 모양을 바꾸어 두 번째 뷰를 만들 필요가 없다. 대신 어느 문장이 어느 이미지와 함께 놓였는지와, 두 종류의 입력을 서로 비교할 수 있는 좌표가 필요하다.

## CLIP이 바나나 사진과 문장을 비교하는 과정

VLM은 이미지와 언어를 함께 다루는 모델이다. CLIP은 2021년 OpenAI가 발표한 VLM으로, 사진과 문장을 각각 벡터로 바꾼 뒤 둘의 유사도를 계산한다. 강의에서 함께 언급하는 DALL-E는 텍스트로 이미지를 생성하는 모델이다. CLIP으로 사진의 설명을 찾을 때는 후보 문장을 준비하고 가장 잘 맞는 것을 고른다.

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig12.png]]
*그림 12. 이미지와 문장 쌍으로 학습한 두 인코더를 후보 범주 분류에 사용하는 과정 (47:00)*

그림 왼쪽은 학습이다. 사진 $N$장과 각각에 대응하는 문장 $N$개가 짝을 이루어 들어간다. 오른쪽은 새 사진 한 장의 분류다. 후보 범주로 만든 문장 벡터들을 미리 준비한 뒤, 새 사진의 벡터와 가장 잘 맞는 범주를 고른다. 두 경우 모두 이미지 하나와 문장 하나의 유사도를 계산하는 연산은 같다.

### 웹에서 얻는 짝과 두 인코더의 출력

CLIP은 웹에서 수집한 약 4억 개의 이미지와 텍스트 쌍으로 학습했다. 사람에게 4억 번 범주 이름을 물어보는 대신 이미지와 함께 게시된 글을 활용한다. 강의는 행사장에 앉은 두 사람의 사진을 예로 들어 어떤 글이 짝이 될 수 있는지 보여 준다.

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig13.png]]
*그림 13. 같은 행사 사진에 붙일 수 있는 캡션과 대체 텍스트 및 메타데이터 (51:40)*

사진의 캡션에는 두 사람이 무엇을 하는지, 대체 텍스트에는 사진이 표시되지 않을 때 전달할 외양이나 장면이 적힐 수 있다. 제목과 설명 같은 메타데이터, 주변 문단도 단서가 된다. 이 방식에서는 짝을 모으기 쉽지만, 행사 전체를 설명하는 문장과 사진 속 사물을 정확히 가리키는 문장의 관련도까지 같아지지는 않는다.

이미지 인코더와 텍스트 인코더는 입력에 맞춰 서로 다른 가중치를 쓴다. 앞의 SimCLR이 같은 종류의 두 뷰에 하나의 $f$를 쓰던 구조와 달라지는 지점이다. 대신 두 인코더의 최종 출력은 같은 차원의 공유 임베딩 공간에 놓인다. 아래 두 화면은 세 번째 학습 쌍에 해당하는 사진 벡터 $I_3$와 문장 벡터 $T_3$가 어디서 나오는지 보여 준다.

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig14.png]]
*그림 14. 바나나 사진의 패치에 위치 정보를 더하고 첫 위치에서 읽는 이미지 벡터 (55:00)*

1. **이미지 쪽**에서는 바나나 사진을 작은 패치로 나눈다. 그림은 네 조각으로 단순화했고 화면의 격자 예시는 ${16\times16=256}$개 패치다. 각 패치를 벡터로 바꾸고 앞에 이미지 전체를 대표할 자리를 하나 둔다. 이 자리가 CLS 토큰이다.
2. 각 자리에 위치 벡터를 더하고 Transformer에 통과시킨다. 패치끼리 정보를 주고받으면 첫 자리의 출력에도 사진 전반의 정보가 반영된다. 그림에서 초록색으로 남긴 첫 출력이 사진을 대표하고, 공유 공간에서 이 사진에 대응하는 벡터가 $I_3$다.

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig15.png]]
*그림 15. 바나나 설명 문장의 마지막 토큰 위치에서 읽는 텍스트 벡터 (57:00)*

3. **텍스트 쪽**에서는 “yellow bunch of bananas”를 토큰으로 나누고 문장 끝에 EOS 토큰을 붙인다. 그림의 단어 단위 분할은 설명을 위한 예다. 실제 학습 설정은 자주 함께 나타나는 단위를 병합하는 BPE를 쓴다.
4. 텍스트 Transformer는 각 자리에서 앞선 토큰을 참조할 수 있다. 마지막 EOS 자리까지 오면 설명 문장 전체가 그 앞에 있으므로 그 위치의 출력을 대표값으로 읽을 수 있다. 공유 공간에서 이 문장의 벡터가 $T_3$다. 이미지에 쓴 첫 자리와 문장에 쓴 마지막 자리를 구별하면 두 그림을 같은 순서로 읽을 수 있다.

### 대각선이 정답인 행렬

이미지 $i$와 문장 $j$의 코사인 유사도를 $s_{ij}$라고 쓰자. 두 벡터를 길이 1로 정규화하면 내적 한 번이 곧 코사인 유사도다.

$$
s_{ij}=\frac{I_i^\top T_j}{\lVert I_i\rVert_2\lVert T_j\rVert_2}.
$$

하나의 배치에서 이미지 $N$장 각각을 문장 $N$개와 비교하면 점수는 $N\times N$개다. 원래 짝의 번호를 맞춰 두었으므로 $s_{11},s_{22},\ldots,s_{NN}$이 정답 칸이다. 그림 오른쪽의 1과 0은 **어느 후보가 정답인지 표시한 표**로 읽으면 된다. 손실이 직접 요구하는 것은 각 행과 열에서 대각선의 정답 확률을 높이는 일이다. 모든 비정답의 코사인 유사도가 정확히 0일 필요는 없다.

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig16.png]]
*그림 16. 각 이미지의 원래 문장을 대각선에 표시한 학습 목표 행렬 (57:40)*

### 같은 정답을 행에서 한 번, 열에서 한 번 찾는 이유

한 행 $i$를 고정하면 질문은 ‘이미지 $i$의 문장은 어느 것인가’다. 분모에서는 문장 번호 $j$만 바뀐다. 한 열 $i$를 고정하면 질문은 ‘문장 $i$에 맞는 이미지는 어느 것인가’로 바뀐다. 이번에는 이미지 번호 $j$만 바뀐다. 두 문제의 정답이 같은 대각선 칸이므로 분자는 같다.

$$
p_{\mathrm{row}}(i)=\frac{e^{s_{ii}/\tau}}{\sum_{j=1}^{N}e^{s_{ij}/\tau}},
\qquad
p_{\mathrm{col}}(i)=\frac{e^{s_{ii}/\tau}}{\sum_{j=1}^{N}e^{s_{ji}/\tau}}.
$$

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig17.png]]
*그림 17. 첫 이미지의 행과 첫 문장의 열에 각각 적용하는 두 교차 엔트로피 (01:00:20)*

SimCLR은 한 뷰를 후보로 놓고 그 뷰 자신을 제외했다. CLIP의 $s_{ii}$에서 같은 $i$를 가진 두 대상은 서로 다른 입력, 즉 사진 한 장과 그 설명이다. 바로 이 칸이 정답이라서 분모에 남긴다. 한 방향에서 볼 후보는 $N$개이고 그중 오답은 $N-1$개다.

예를 들어 이미지와 문장이 세 쌍이고, 온도를 적용한 뒤의 가중치 $e^{s_{ij}/\tau}$가 아래와 같다고 하자. 표의 숫자는 설명용 가중치이므로 코사인 유사도의 범위인 −1부터 1까지보다 클 수 있다.

| 이미지와 문장 | 문장 1 | 문장 2 | 문장 3 |
|---|---:|---:|---:|
| 이미지 1 | **8** | 1 | 1 |
| 이미지 2 | 4 | **6** | 1 |
| 이미지 3 | 2 | 1 | **7** |

첫 이미지에서 첫 문장을 고를 확률은 ${8/(8+1+1)=0.8}$이다. 반대로 첫 문장에서 첫 이미지를 고를 확률은 ${8/(8+4+2)\approx0.571}$이다. 첫 이미지에서 볼 때 헷갈리는 문장은 거의 없지만, 첫 문장에는 두 번째 이미지도 꽤 잘 맞기 때문이다. 첫 짝의 두 손실은 각각 $-\log 0.8\approx0.223$과 $-\log(8/14)\approx0.560$이다.

강의 슬라이드는 두 방향의 손실을 더한 뒤 쌍 수 $N$으로 나눈다. 같은 방법으로 두 번째와 세 번째 대각선에서도 행과 열의 확률을 구한다.

$$
\mathcal L_{\mathrm{CLIP}}=-\frac{1}{N}\sum_{i=1}^{N}
\big[\log p_{\mathrm{row}}(i)+\log p_{\mathrm{col}}(i)\big].
$$

위 예제의 두 번째 짝에서는 행 확률이 ${6/11}$, 열 확률이 ${6/8}$이다. 세 번째 짝은 각각 ${7/10}$, ${7/9}$다. 여섯 음의 로그를 더해 3으로 나누면 슬라이드 방식의 배치 손실은 약 0.762다. 두 방향까지 평균해 ${2N}$으로 나누는 표기에서는 값이 절반이 된다. 어느 표기를 써도 경쟁할 행과 열, 정답이 놓인 칸은 같다.

언어 모델의 다음 토큰 예측과 연결되는 부분은 ‘후보 점수에서 정답의 확률을 구하고 음의 로그를 취한다’는 교차 엔트로피 계산이다. 언어 모델의 후보는 어휘 목록의 토큰들이고, 여기서는 같은 배치에 들어온 문장들 또는 이미지들이다. 따라서 CLIP의 이 손실을 계산할 때 문장을 한 단어씩 생성할 필요가 없다.

## 새 사진을 분류하거나 설명을 찾는 방법

### 클래스 이름이 새 분류기의 후보가 된다

Zero-shot 분류에서는 새 과제의 레이블이 붙은 사진으로 가중치를 갱신하지 않고, 분류할 이름만 미리 지정한다. 예를 들어 CIFAR-10의 열 가지 범주를 후보로 정한 뒤 각 이름을 “a photo of a …” 같은 틀에 넣어 열 개 문장을 만든다. 사진 한 장을 이미지 벡터 $v$로, 범주별 문장을 텍스트 벡터 $t_c$로 바꾼다.

$$
\hat c=\arg\max_c\,s(v,t_c).
$$

$\arg\max$는 가장 큰 점수를 얻은 **범주의 번호**를 반환한다. 비행기, 자동차, 개의 점수가 각각 0.12, 0.20, 0.71이면 예측은 ‘개’다. 범주 목록이 고정되어 있으면 텍스트 벡터는 한 번만 계산해 두고 새 사진마다 이미지 벡터만 다시 구하면 된다.

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig18.png]]
*그림 18. 후보 범주 열 개의 문장 벡터와 새로운 사진 한 장을 비교하는 분류 (01:02:20)*

같은 계산으로 사진과 어울리는 설명문도 찾을 수 있다. 분류할 때는 범주 이름으로 만든 문장을 비교하고, 설명을 검색할 때는 이미 준비한 설명들을 비교한다. 어느 경우든 주어지지 않은 후보를 답으로 낼 수는 없다. 위성 영상이나 의료 영상처럼 웹 사진과 다른 도메인에서는 강의가 소개하는 또 다른 선택이 있다. 해당 과제 데이터를 확보해 모델을 fine-tuning하는 것이다.

### 여러 프롬프트의 평균은 어디에서 구하는가

단어 하나보다 문장이 학습 때 본 설명과 형식이 가깝다. ‘dog’를 단독으로 줄 수도 있지만 “A photo of a dog, a type of pet”처럼 사진임을 밝히고 범주의 맥락을 줄 수도 있다. 강의는 ImageNet에서 문장 틀을 적용했을 때 top-1 정확도가 1.3%p, 약 80개의 문맥 프롬프트를 활용한 설정에서 3.5%p 개선됐다고 소개한다. 두 개선 수치를 더해 별도의 향상 폭을 계산하지 않는다.

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig19.png]]
*그림 19. 한 범주의 프롬프트별 벡터를 평균하는 방법과 ImageNet 정확도 변화 (01:05:00)*

후보 클래스 하나에 대해 서로 다른 문장 80개를 인코딩하면 길이가 같은 벡터 80개가 나온다. 이들의 평균 방향을 그 클래스의 대표 벡터로 쓴다. 클래스가 10개라면 준비 단계에서는 문장 800개를 인코딩하지만, 사진 한 장을 분류할 때 비교할 대표 벡터는 10개다. 개별 프롬프트가 낸 확률을 사후에 평균하는 것과 계산 순서가 다르다.

$$
\bar t_c=\frac{1}{K}\sum_{k=1}^{K}t_{c,k},
\qquad \hat c=\arg\max_c s(v,\bar t_c).
$$

여기서 $K$는 클래스당 프롬프트 수, $t_{c,k}$는 클래스 $c$의 $k$번째 프롬프트를 나타내는 텍스트 임베딩이다. 마지막에 코사인 유사도를 쓰므로 비교에 쓰이는 것은 평균 벡터의 방향이다.

## 학습 규모와 평가 결과를 읽는 법

### 모델과 자원 수치의 대응

CLIP을 하나의 이미지 인코더 이름으로 이해하면 학습 비용과 성능 수치를 잘못 연결하기 쉽다. 강의는 이미지 쪽에 ResNet 다섯 종과 ViT 세 종을 적용한 실험을 소개한다. 다음 표의 GPU 수와 학습 일수는 대형 ResNet에 해당하고, 가장 좋은 zero-shot 모델로 소개한 것은 ViT 계열이다.

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig20.png]]
*그림 20. 이미지 인코더 여덟 종과 배치 크기 및 대형 ResNet의 학습 자원 (01:07:40)*

| 항목 | 강의 화면의 설정 | 수치의 의미 |
|---|---|---|
| 이미지 인코더 | RN50, RN101, RN50×4, RN50×16, RN50×64 / ViT-B/32, ViT-B/16, ViT-L/14 | 그림에서 분류 성능이 가장 높았다고 표시한 모델은 ViT-L/14다. 여기서 14는 정사각 패치 한 변의 픽셀 수다 |
| 텍스트 인코더 | 앞선 토큰만 참조하는 Transformer, BPE, 최대 77토큰 | 마지막 토큰은 앞의 토큰들을 참조해 문장 전체의 표현을 담을 수 있다 |
| 배치 크기 | 이미지와 텍스트 32,768쌍 | 한 이미지에서 대응 문장 하나와 같은 배치의 다른 문장 32,767개를 나란히 비교할 수 있다 |
| 대형 ResNet의 학습 | RN50×64, V100 GPU 592개, 18일 | 웹 데이터 규모뿐 아니라 큰 배치와 모델을 함께 학습하는 데 들어간 자원이다 |

### 첫 번째 비교는 새 과제의 레이블 사용 여부가 다르다

막대그래프의 가로값은 zero-shot CLIP 점수에서 ResNet-50의 linear probe 점수를 뺀 차이다. ResNet 쪽은 각 과제의 정답 레이블로 선형 분류층을 학습했고, CLIP 쪽은 범주 문장만으로 예측했다. 0보다 오른쪽이면 CLIP이 높고 왼쪽이면 선형 분류기가 높다. 그림은 총 27개 데이터셋 중 16개에서 CLIP이 앞섰다고 보고한다.

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig21.png]]
*그림 21. 데이터셋별로 비교한 zero-shot CLIP과 ResNet-50 선형 분류기의 점수 차이 (01:09:00)*

| 데이터셋 | CLIP과 선형 분류기의 점수 차이 | 읽을 점 |
|---|---:|---|
| StanfordCars / Food101 | +28.9%p / +22.5%p | 자동차와 음식 분류에서 과제별 레이블 없이도 높은 점수를 얻었다 |
| Kinetics700 / UCF101 | +14.5%p / +7.7%p | 강의는 동작을 표현하는 문장과의 연결을 가능한 설명으로 든다 |
| STL10 | +3.0%p | 슬라이드는 당시의 최고 성능으로 소개한다 |
| PatchCamelyon / EuroSAT | −19.5%p / −37.1%p | 의료 영상과 위성 영상에서는 과제별 분류층을 학습한 쪽이 높다 |

결과는 웹에서 수집한 짝으로 배운 표현이 어디까지 통하는지 보여 준다. 자동차에서 큰 차이로 앞선 모델도 조직 영상과 위성 영상에서는 뒤진다. 따라서 새 과제에서 기대할 수 있는 성능을 평가할 때에는 레이블 사용 여부와 이미지의 성격을 함께 살펴야 한다.

### 두 번째 비교는 같은 이름의 사물이 다른 모습으로 나타나는 경우다

다음 표의 비교 대상은 **ImageNet으로 학습한 ResNet-101**이다. 화면의 사진들은 ‘바나나’라는 한 범주의 예시이고, 오른쪽 수치는 각 데이터셋 전체의 top-1 정확도다. 그림, 스케치, 복잡한 배경 속 사진에서는 같은 이름을 유지해도 실제로 알아보는 데 필요한 시각적 단서가 달라진다.

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig22.png]]
*그림 22. 바나나 예시와 함께 비교한 ImageNet 및 다섯 변형 데이터셋의 정확도 (01:11:00)*

| 평가 데이터셋 | ResNet-101 | zero-shot CLIP | 차이 (CLIP − ResNet) |
|---|---:|---:|---:|
| ImageNet | 76.2% | 76.2% | 0.0%p |
| ImageNetV2 | 64.3% | 70.1% | +5.8%p |
| ImageNet-R | 37.7% | 88.9% | +51.2%p |
| ObjectNet | 32.6% | 72.3% | +39.7%p |
| ImageNet Sketch | 25.2% | 60.2% | +35.0%p |
| ImageNet-A | 2.7% | 77.1% | +74.4%p |

원래 ImageNet에서는 두 모델이 76.2%로 같다. 새로 수집한 ImageNetV2에서는 ResNet-101이 11.9%p, CLIP이 6.1%p 하락한다. 따라서 V2의 70.1%는 CLIP의 정확도이고 두 모델의 격차는 5.8%p다. 오래 사용한 평가 세트의 점수가 같아도 새 사진에서 결과가 같으리라고 예상하기 어려운 사례다. 나머지 행들은 표현 양식과 대상 구성이 서로 다른 평가이므로 각 행 안에서 두 모델을 비교하는 것이 적절하다.

### 후보 순위에서 보이는 성공과 오류

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig23.png]]
*그림 23. 이미지별 후보 설명의 순위와 항공기 사진에서 엇갈린 정답과 예측 (01:12:20)*

왼쪽 위 캥거루 사진에서는 정답 설명이 후보 102개 중 1위이고 화면의 정답 확률은 99.81%다. 왼쪽 아래 맥주병 역시 후보 1,000개 중 정답이 1위다. 반면 오른쪽 아래 항공기는 가장 높은 점수를 받은 문장이 MD-90, 정답 레이블은 Boeing 717이다. 정답은 후보 100개 중 2위이고 배정된 확률은 9.91%다. 비슷한 기종까지 좁혀도 정확한 기종명을 요구하는 top-1 평가에서는 오답이다.

## 공유 임베딩 이후의 모델과 강의 실습

강의 마지막은 이미지 전체와 문장 전체의 대응을 넘어서는 문제를 소개한다. 예를 들어 “바나나가 있다”라는 문장과 사진이 잘 맞는다는 점수만으로는 바나나가 사진의 어느 위치에 있는지 알 수 없다. Grounding은 문장에 등장하는 대상을 이미지 안의 위치와 연결하는 작업이다.

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig24.png]]
*그림 24. 공유 공간 검색에서 문장 생성과 물체 위치 연결로 확장되는 모델 계열 (01:13:00)*

| 화면의 분류 | 예시 | CLIP 다음에 살펴볼 차이 |
|---|---|---|
| 검색과 표현 정렬 | SigLIP, OpenCLIP, EVA-CLIP | SigLIP은 쌍의 일치 여부를 sigmoid 기반 손실로 학습한다. 나머지 두 예는 공개 학습 모델과 학습 설정의 확장을 보여 준다 |
| 생성과 언어 모델 연결 | CoCa, BLIP-2, Flamingo, LLaVA | 캡션을 생성하거나 시각 표현을 언어 모델에 전달해 텍스트를 출력한다 |
| 여러 과제 및 위치 연결 | Florence-2, PaLI-X, Kosmos-2 | 캡션, 글자 인식, 위치 연결 등 모델별로 다루는 출력의 범위가 달라진다 |

![[assets/fairlab-2026-physical-ai-lecture-7-vision-language-model/fig25.png]]
*그림 25. ViT-B/32로 후보 문장과 사진의 유사도를 계산하는 실습의 입출력 (01:13:40)*

마지막 실습 화면은 OpenAI가 학습해 공개한 ViT-B/32로 사진 한 장을 분류하는 절차를 제시한다. 후보 문장들을 텍스트 인코더로 변환하고 사진을 이미지 인코더로 변환한 뒤, 코사인 유사도가 가장 큰 문장의 레이블을 반환한다. 이 실습에서 바꿔 볼 입력은 후보 문장과 사진이다. 같은 사진이라도 후보 범주를 바꾸면 가장 높은 점수를 얻는 답이 바뀔 수 있다.

## 핵심 용어

| 용어 | 이 강의에서의 뜻 |
|---|---|
| 마진 | 쌍 손실에서는 음성에 요구하는 최소 거리, triplet loss에서는 음성과 양성의 제곱거리 사이에 요구하는 최소 차이 |
| Hard negative | 기준과 다른 대상이지만 현재 임베딩에서는 가깝게 놓여 모델이 혼동하는 음성 후보 |
| 투영층 | SimCLR에서 인코더의 표현을 대조 손실 계산용 벡터로 바꾸는 층. 후속 분류에는 이 층 앞의 표현을 쓴다 |
| InfoNCE | 후보들의 점수를 확률로 바꾸고 실제 짝에 할당한 확률의 음의 로그를 줄이는 손실 |
| 공유 임베딩 공간 | 서로 다른 인코더에서 얻은 사진과 문장 벡터를 같은 유사도 기준으로 비교하는 공간 |
| Linear probe | 학습된 표현을 고정하고 선형 분류층만 학습해, 그 표현에서 정답을 얼마나 쉽게 읽어낼 수 있는지 평가하는 방법 |

## 관련 페이지

- [[llms/fairlab-2026-physical-ai-lecture-5-transformer-1|피지컬AI 5강 트랜스포머 1]]에서 내적 점수를 정규화하는 과정과 위치 정보가 필요한 이유를 확인할 수 있다.
- [[llms/fairlab-2026-physical-ai-lecture-6-transformer-2|피지컬AI 6강 트랜스포머 2]]는 ViT가 사진을 패치로 바꾸는 과정과 인과적 마스크를 설명한다. CLIP의 두 인코더를 읽을 때 필요한 선행 내용이다.
