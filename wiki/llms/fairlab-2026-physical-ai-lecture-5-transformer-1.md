---
title: "[피지컬AI 5강] 트랜스포머 1"
type: video
year: 2026
category: llms
channel: "최용훈의 AI 강의실"
url: "https://www.youtube.com/watch?v=i7_VoTFLD8E"
duration: PT1H13M14S
raw_path: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1.md
raw_filename: fairlab-2026-physical-ai-lecture-5-transformer-1.md
source_collection: external
tags: [transformer, encoder, self-attention, positional-encoding]
source: fairlab-2026-physical-ai-lecture-5-transformer-1.md
figures:
  - id: fig01
    label: "Frame 05:22"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig01.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1-figures/fig01.png
    timestamp: "05:22"
    strategy: keyframe
    caption: "도서관에서 검색어를 책 제목과 대조하고 해당 책의 본문을 읽는 과정"
    curated: true
  - id: fig02
    label: "Frame 11:08"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig02.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1-figures/fig02.png
    timestamp: "11:08"
    strategy: keyframe
    caption: "토큰 한 개의 투영과 문장 전체의 투영에 같은 가중치 행렬을 쓰는 과정"
    curated: true
  - id: fig03
    label: "Frame 14:44"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig03.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1-figures/fig03.png
    timestamp: "14:44"
    strategy: keyframe
    caption: "첫 토큰의 query를 세 key와 비교해 가중치 세 개를 얻는 단계"
    curated: true
  - id: fig04
    label: "Frame 16:53"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig04.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1-figures/fig04.png
    timestamp: "16:53"
    strategy: keyframe
    caption: "세 value에 각각 0.95, 0.02, 0.03을 곱해 첫 위치의 벡터를 만드는 계산"
    curated: true
  - id: fig05
    label: "Frame 19:44"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig05.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1-figures/fig05.png
    timestamp: "19:44"
    strategy: keyframe
    caption: "두 번째 토큰으로 query를 옮겨도 입력과 출력의 행 수와 너비가 일치하는 구조"
    curated: true
  - id: fig06
    label: "Frame 25:50"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig06.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1-figures/fig06.png
    timestamp: "25:50"
    strategy: keyframe
    caption: "station이 train의 정보를 0.40, 자신의 정보를 0.45의 가중치로 읽는 예시"
    curated: true
  - id: fig07
    label: "Frame 28:40"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig07.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1-figures/fig07.png
    timestamp: "28:40"
    strategy: keyframe
    caption: "다섯 토큰의 첫 층 출력을 다음 층 입력으로 전달하는 연결"
    curated: true
  - id: fig08
    label: "Frame 31:42"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig08.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1-figures/fig08.png
    timestamp: "31:42"
    strategy: keyframe
    caption: "마지막 층의 유효 토큰을 평균 내고 분류기나 회귀기에 연결하는 구조"
    curated: true
  - id: fig09
    label: "Frame 36:30"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig09.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1-figures/fig09.png
    timestamp: "36:30"
    strategy: keyframe
    caption: "입력 앞에 추가한 분류 토큰의 마지막 표현을 분류기로 읽는 구조"
    curated: true
  - id: fig10
    label: "Frame 39:23"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig10.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1-figures/fig10.png
    timestamp: "39:23"
    strategy: keyframe
    caption: "텍스트와 이미지, 오디오 등에서 입력 임베딩을 만드는 단위와 인코더의 위치"
    curated: true
  - id: fig11
    label: "Frame 44:17"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig11.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1-figures/fig11.png
    timestamp: "44:17"
    strategy: keyframe
    caption: "대명사 it을 기준으로 두 헤드가 animal과 tired를 서로 다르게 참조하는 예시"
    curated: true
  - id: fig12
    label: "Frame 47:45"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig12.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1-figures/fig12.png
    timestamp: "47:45"
    strategy: keyframe
    caption: "여덟 헤드의 출력을 열 방향으로 이어 붙이고 출력 행렬을 곱하는 과정"
    curated: true
  - id: fig13
    label: "Frame 48:42"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig13.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1-figures/fig13.png
    timestamp: "48:42"
    strategy: keyframe
    caption: "Thinking Machines의 두 토큰에서 여러 헤드의 출력을 만들어 다음 블록에 전달하는 순서"
    curated: true
  - id: fig14
    label: "Frame 49:40"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig14.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1-figures/fig14.png
    timestamp: "49:40"
    strategy: keyframe
    caption: "전체 토큰 쌍을 계산하는 방식과 긴 입력을 처리하는 세 가지 대안"
    curated: true
  - id: fig15
    label: "Frame 54:07"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig15.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1-figures/fig15.png
    timestamp: "54:07"
    strategy: keyframe
    caption: "위치별 신경망의 두 선형변환과 한 입력 행에서 한 출력 행을 만드는 행렬곱"
    curated: true
  - id: fig16
    label: "Frame 56:42"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig16.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1-figures/fig16.png
    timestamp: "56:42"
    strategy: keyframe
    caption: "attention과 위치별 신경망에 각각 잔차 경로를 둔 인코더 블록의 반복"
    curated: true
  - id: fig17
    label: "Frame 59:30"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig17.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1-figures/fig17.png
    timestamp: "59:30"
    strategy: keyframe
    caption: "토큰 임베딩에 더하는 위치 벡터와 짝수 및 홀수 성분을 정하는 삼각함수"
    curated: true
  - id: fig18
    label: "Frame 01:04:48"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig18.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1-figures/fig18.png
    timestamp: "01:04:48"
    strategy: keyframe
    caption: "토큰 10개의 위치를 64개 성분으로 나타낸 고정 위치 인코딩"
    curated: true
  - id: fig19
    label: "Frame 01:05:58"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig19.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1-figures/fig19.png
    timestamp: "01:05:58"
    strategy: keyframe
    caption: "위치 128개와 임베딩 512차원에서 성분마다 달라지는 진동 속도"
    curated: true
  - id: fig20
    label: "Frame 01:06:57"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig20.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1-figures/fig20.png
    timestamp: "01:06:57"
    strategy: keyframe
    caption: "North by Northwest의 세 입력 벡터에 각 위치의 네 성분을 더하는 과정"
    curated: true
  - id: fig21
    label: "Frame 01:11:49"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig21.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1-figures/fig21.png
    timestamp: "01:11:49"
    strategy: keyframe
    caption: "고정 위치 인코딩과 학습형 위치 임베딩의 파라미터 및 길이 제약 비교"
    curated: true
  - id: fig22
    label: "Frame 01:12:46"
    kind: figure
    file: assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig22.png
    raw: raw/videos/fairlab-2026-physical-ai-lecture-5-transformer-1-figures/fig22.png
    timestamp: "01:12:46"
    strategy: keyframe
    caption: "입력에 위치 벡터를 더하는 방법과 attention 내부에서 위치 관계를 반영하는 방법"
    curated: true
---

## 요약

*The train left the station.* 이 문장에서 마지막 단어는 기차역을 뜻한다. 하지만 임베딩 표에서 station의 벡터를 꺼내는 순간에는 기차역인지 방송국인지 구별할 단서가 없다. Transformer 인코더는 station의 자리에 새 벡터를 쓰면서 train을 비롯한 주변 단어에서 읽은 정보를 반영한다. 입력이 다섯 토큰이면 마지막 층에도 벡터가 다섯 개 남는다. 달라진 것은 각 벡터가 담는 내용이다.

강의의 전체 구조도에서 왼쪽이 인코더다. 그림은 아래에서 위로 읽는다. 토큰을 같은 너비의 벡터로 바꾸고 위치 벡터를 더한 뒤, 여러 블록을 통과시켜 문맥을 반영한 표현을 만든다. 오른쪽 디코더의 생성 과정은 후속 강의의 주제다.

![[assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig10.png]]
*그림 10. 텍스트와 이미지, 오디오 등에서 입력 임베딩을 만드는 단위와 인코더의 위치 (39:23)*

| 인코더를 따라 읽는 순서 | 추적할 대상 | 영상으로 이동 |
|---|---|---|
| 입력을 세 가지로 투영 | 한 단어가 무엇을 찾고, 무엇으로 검색되며, 어떤 정보를 보낼지 | [05:22](https://www.youtube.com/watch?v=i7_VoTFLD8E&t=322s) |
| 토큰 사이에서 정보 읽기 | 점수 한 개, 가중치 한 행, 출력 벡터 한 개의 차이 | [16:53](https://www.youtube.com/watch?v=i7_VoTFLD8E&t=1013s) |
| 문장 단위 예측 | 평균을 낼 위치와 패딩을 제외할 위치 | [31:42](https://www.youtube.com/watch?v=i7_VoTFLD8E&t=1902s) |
| 여러 헤드와 블록 결합 | 토큰 사이의 계산과 한 토큰 내부의 계산 | [44:17](https://www.youtube.com/watch?v=i7_VoTFLD8E&t=2657s) |
| 입력에 순서 부여 | 문장 안의 위치와 벡터 안의 성분 번호 | [59:30](https://www.youtube.com/watch?v=i7_VoTFLD8E&t=3570s) |

## 검색어에서 세 벡터까지

도서관에서 ‘딥러닝’으로 책을 검색한다고 하자. 입력한 검색어가 **query**다. 각 책의 제목이나 키워드는 검색어와 비교할 **key**이고, 그 책에서 읽을 내용은 **value**다. key와 value는 같은 책에 속한 한 쌍이다. 검색어와 제목이 잘 맞으면 그 제목에 딸린 본문을 많이 읽을 이유가 생긴다.

![[assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig01.png]]
*그림 1. 도서관에서 검색어를 책 제목과 대조하고 해당 책의 본문을 읽는 과정 (05:22)*

attention은 이 생각을 벡터 연산으로 옮긴다. 현재 토큰의 query로 각 후보의 key에 점수를 매기고, 점수가 정하는 비율만큼 후보들의 value를 섞는다. 따라서 한 번의 조회로 여러 위치에서 동시에 정보를 가져올 수 있다. self-attention에서 ‘self’는 검색하는 쪽과 검색 대상이 **같은 시퀀스**에서 나온다는 뜻이다. station도 자기 자신과 train 양쪽을 참조할 수 있다.

### 한 토큰에서 문장 행렬로

강의는 한 토큰을 가로로 놓은 행벡터로 그린다. 토큰 번호로 임베딩 표에서 한 행을 꺼내면 그 토큰을 나타내는 숫자들이 나온다. 그림처럼 어휘 중 해당 단어의 칸만 1인 원핫 벡터를 표에 곱해도 같은 행을 얻는다. 임베딩 표는 미리 학습해 고정할 수도 있고 과제와 함께 학습할 수도 있다.

$n$은 토큰 개수, $d_{\mathrm{model}}$은 토큰 하나를 표현하는 성분 개수다. 강의 그림의 $m$이 이 모델 너비에 해당한다. 첫 토큰의 행을 $x_1$이라 하면 학습할 행렬 세 개가 같은 행에서 세 가지 표현을 만든다.

$$
q_1=x_1 W^Q,\qquad k_1=x_1 W^K,\qquad v_1=x_1 W^V.
$$

예를 들어 $x_1$이 네 성분이고 $W^Q$의 크기가 4행 3열이면 결과 $q_1$은 세 성분이다. $q_1$의 첫 성분은 $x_1$의 네 수에 $W^Q$의 첫 열에 있는 네 수를 각각 곱해 더한 값이다. 두 번째와 세 번째 열에도 같은 계산을 한다. $W^K$와 $W^V$는 별도로 배우므로 같은 토큰에서도 서로 다른 벡터가 나온다.

![[assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig02.png]]
*그림 2. 토큰 한 개의 투영과 문장 전체의 투영에 같은 가중치 행렬을 쓰는 과정 (11:08)*

문장 전체를 처리할 때는 각 $x_i$를 한 행씩 쌓아 입력 행렬 $X$를 만든다. 모든 행에 같은 $W^Q$를 곱한 결과가 $Q=XW^Q$다. 두 번째 토큰에 쓸 가중치 행렬을 새로 만들 필요가 없다. 학습 중에는 최종 과제의 손실을 줄이는 방향으로 행렬이 바뀌고, 학습을 마치면 새 문장에도 같은 행렬을 적용한다.

| 행렬 | 크기 | 한 행을 읽는 법 |
|---|---|---|
| $X$ | $n\times d_{\mathrm{model}}$ | 한 위치의 입력 표현 |
| $Q=XW^Q$ | $n\times d_k$ | 그 위치가 정보를 찾을 때 쓰는 query |
| $K=XW^K$ | $n\times d_k$ | 다른 위치가 이 위치를 찾을 때 비교하는 key |
| $V=XW^V$ | $n\times d_v$ | 그 위치에서 실제로 전달할 내용 |

$d_k$는 **한 헤드에 있는 key 하나의 성분 수**다. 내적을 하려면 query의 성분 수도 $d_k$여야 한다. 반면 value에는 나중에 숫자 하나를 곱하므로 그 너비 $d_v$는 별도로 정할 수 있다. 강의의 단순화한 그림에서는 셋의 너비가 같다.

## 한 위치의 계산

### 내적으로 점수를 매기고 한 행을 정규화하는 과정

첫 토큰에서 정보를 읽을 때 query는 $q_1$ 하나로 고정한다. 첫째, 둘째, 셋째 토큰의 key를 차례로 대입해 숫자 세 개를 얻는다. 일반적으로 $i$는 읽는 위치, $j$는 읽히는 위치다. 행벡터끼리 비교하므로 $k_j$를 세워서 곱한다. 위첨자 $\mathsf T$는 행과 열을 바꾸는 전치다.

$$
s_{ij}=\frac{q_i k_j^{\mathsf T}}{\sqrt{d_k}}
      =\frac{\sum_{r=1}^{d_k}q_{ir}k_{jr}}{\sqrt{d_k}}.
$$

분자의 내적은 성분끼리 곱해 모두 더한 값이다. 두 벡터가 비슷한 방향을 향하고 길이도 크면 큰 양수가 나온다. 점수에는 벡터의 길이도 반영된다. 같은 토큰에서 얻은 $q_i$와 $k_i$도 서로 다른 행렬을 거치므로 자기 위치의 점수가 반드시 가장 크지는 않다.

분모는 성분 수가 늘어남에 따라 점수의 크기가 달라지는 효과를 줄인다. 각 성분의 곱이 독립이고 분산이 1인 단순한 경우, $d_k$개를 더한 내적의 분산은 $d_k$, 표준편차는 $\sqrt{d_k}$다. 이 값으로 나누면 점수의 전형적인 크기가 비슷하게 유지된다. 점수 차이가 지나치게 크면 다음 단계에서 가중치가 한 후보에 거의 전부 몰린다.

![[assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig03.png]]
*그림 3. 첫 토큰의 query를 세 key와 비교해 가중치 세 개를 얻는 단계 (14:44)*

softmax는 한 query가 얻은 점수들로 합이 1인 가중치 한 행을 만든다. 아래 분모의 $\ell$은 **같은 query가 볼 수 있는 모든 key**를 순회한다. $s_{ij}$는 정규화 전 점수이고 $\alpha_{ij}$는 실제 혼합 비율이다.

$$
\alpha_{ij}=\frac{\exp(s_{ij})}{\sum_{\ell=1}^{n}\exp(s_{i\ell})},
\qquad
a_i=\sum_{j=1}^{n}\alpha_{ij}v_j.
$$

강의의 첫 토큰 예시에서는 세 가중치가 0.95, 0.02, 0.03이다. 첫 value의 **모든 성분**에 0.95를 곱하고 나머지 두 value에도 각각의 비율을 곱해 성분별로 더한다. 점수 세 개에서 가중치 세 개를 거쳐, 최종적으로 $d_v$개 성분을 가진 벡터 $a_1$ 하나가 남는다.

![[assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig04.png]]
*그림 4. 세 value에 각각 0.95, 0.02, 0.03을 곱해 첫 위치의 벡터를 만드는 계산 (16:53)*

### 숫자로 따라가는 세 토큰 예제

다음은 내적부터 가중합까지 직접 검산할 수 있도록 만든 계산 예제다. 첫 query를 $(1,1,1,1)$로 두면 $d_k=4$이므로 내적을 2로 나눈다. value는 결과를 두 성분만으로 읽을 수 있게 정했다.

| 후보 | key | 첫 query와의 내적 | 보정한 점수 | value |
|---|---|---:|---:|---|
| 첫째 | $(1,1,0,0)$ | 2 | 1 | $(2,0)$ |
| 둘째 | $(1,-1,0,0)$ | 0 | 0 | $(0,2)$ |
| 셋째 | $(0,0,-1,1)$ | 0 | 0 | $(2,2)$ |

점수 행은 $(1,0,0)$이다. 지수함수를 취하면 $(e,1,1)$이 되고, 세 항을 합한 $e+2$로 나누면 가중치가 약 $(0.576,0.212,0.212)$가 된다. 점수가 0인 두 후보도 정보를 보낸다. $\exp(0)=1$이기 때문이다.

$$
a_1 \approx 0.576(2,0)+0.212(0,2)+0.212(2,2)
      =(1.576,\,0.848).
$$

결과의 첫 성분에는 첫째와 셋째 value가 기여했고 둘째 성분에는 둘째와 셋째 value가 기여했다. 두 번째 위치의 출력을 구하려면 같은 key와 value를 두고 query만 $q_2$로 바꾼다. 어떤 정보를 가져오는지는 **읽는 위치**에 따라서도 달라진다.

### 모든 위치를 한 번에 계산하는 식

$$
S=\frac{QK^{\mathsf T}}{\sqrt{d_k}},\qquad
P=\operatorname{softmax}_{\mathrm{row}}(S),\qquad
A=PV,\qquad H=AW^O.
$$

$K^{\mathsf T}$의 크기는 $d_k\times n$이므로 $QK^{\mathsf T}$는 $n\times n$이다. $S$의 첫 행은 위에서 따로 계산한 첫 query의 점수들이다. 각 행을 독립적으로 정규화한 $P$에 $V$를 곱하면 $A$의 각 행은 해당 query가 읽은 value의 가중합이 된다.

$W^O$는 출력 투영 행렬이다. 단일 헤드라면 $d_v\times d_{\mathrm{model}}$ 크기로 두어 $a_i$의 성분을 다시 조합하고 모델 너비의 $h_i$를 만든다. 여기서 복원하는 것은 입력 벡터의 너비다. 가중합을 거쳐 문맥이 들어왔으므로 $h_i$와 $x_i$의 값은 다를 수 있다.

![[assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig05.png]]
*그림 5. 두 번째 토큰으로 query를 옮겨도 입력과 출력의 행 수와 너비가 일치하는 구조 (19:44)*

슬라이드에 첫째와 둘째 query가 차례로 나타나는 것은 계산을 설명하기 위해서다. 두 번째 출력은 첫 번째 출력을 기다릴 필요가 없다. 같은 층의 모든 query가 이미 준비된 $K,V$를 읽으므로 행렬곱 한 번으로 모든 위치의 가중합을 구한다. 다음 *층*은 이 층의 출력을 받아 계산한다.

## 문맥을 읽은 토큰에서 문장 분류까지

### 기차역을 뜻하는 다섯 번째 벡터

*The train left the station*의 마지막 위치에서 query를 만들면 다섯 단어의 key 모두에 점수를 매긴다. 강의 화면에서 station이 얻은 가중치는 다음과 같다. 앞에서부터 단어 순서대로 읽으면 된다.

$$
a_5=0.02v_{\mathrm{the}_1}+0.40v_{\mathrm{train}}+
0.10v_{\mathrm{left}}+0.03v_{\mathrm{the}_4}+0.45v_{\mathrm{station}}.
$$

![[assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig06.png]]
*그림 6. station이 train의 정보를 0.40, 자신의 정보를 0.45의 가중치로 읽는 예시 (25:50)*

station 자신의 value는 0.45, train의 value는 0.40의 비율로 들어온다. station의 원래 어휘 정보가 남으면서 기차와 관련된 성분도 출력에 섞인다. 0.40은 이 문장과 이 query를 설명하는 예시 가중치다. train과 station 사이에 항상 부여하는 사전 점수로 읽으면 다른 문장에서 의미가 바뀌는 원리를 놓치게 된다.

첫 블록을 거친 다섯 벡터를 $H^{(1)}$이라고 쓴다. 괄호 속 숫자는 층 번호이고 $h_5^{(1)}$의 아래 숫자는 여전히 다섯 번째 토큰을 가리킨다. 두 번째 층에서는 이미 train의 정보를 담은 $h_5^{(1)}$이 새 query, key, value를 만드는 재료가 된다. 층을 쌓을수록 관련 단어들의 표현이 가까워질 수 있다는 강의의 도식은 이런 문맥 반영을 나타낸다. 모든 단어 쌍의 거리가 매 층 감소해야 한다는 조건은 없다.

![[assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig07.png]]
*그림 7. 다섯 토큰의 첫 층 출력을 다음 층 입력으로 전달하는 연결 (28:40)*

### 평균을 내는 위치와 패딩을 가리는 위치

인코더 끝에 벡터가 다섯 개 남아도 뉴스 주제는 문장당 하나만 예측하면 된다. 강의의 첫 방법은 **유효한 토큰 위치의 마지막 벡터들을 성분별로 평균** 내는 것이다. 그렇게 만든 문장 벡터에 분류기를 붙이면 주식, 야구, 정치 같은 범주의 확률을 얻고, 회귀기를 붙이면 연속값을 예측할 수 있다.

![[assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig08.png]]
*그림 8. 마지막 층의 유효 토큰을 평균 내고 분류기나 회귀기에 연결하는 구조 (31:42)*

한 배치의 길이를 128자리에 맞췄는데 어떤 문장의 실제 토큰이 30개라면 나머지 98자리는 패딩이다. 배열 크기를 맞춘 뒤에도 모델이 실제 데이터를 읽는 범위를 지정해야 한다. 특히 패딩의 입력값을 0으로 두어도 그 위치의 내적 점수 0은 softmax에서 양의 몫을 받는다.

| 단계 | 패딩을 처리하는 방법 | 그 이유 |
|---|---|---|
| attention | 패딩인 key의 점수를 softmax **전에** $-\infty$로 둔다. | 해당 항의 지수값이 0이므로 실제 key의 가중치 합이 1로 유지된다. |
| 평균 | 유효한 30개 행만 더해 30으로 나눈다. | 분모가 128이면 같은 문장도 패딩 길이에 따라 크기가 달라진다. |
| 토큰별 손실 | 정답이 있는 유효 위치의 예측만 손실에 포함한다. | 길이를 맞춘 자리가 학습 목표에 기여하는 일을 막는다. 문장 분류는 문장당 정답 하나를 쓴다. |

앞의 세 토큰 계산에서 셋째 자리를 패딩으로 바꿔 보면 차이가 드러난다. 점수는 $(1,0,-\infty)$, 가중치는 약 $(0.731,0.269,0)$이다. 먼저 계산한 가중치 $(0.576,0.212,0.212)$에서 마지막 값만 지우면 합이 0.788에 그친다. 먼저 점수를 가리면 분모도 $e+1$로 바뀌어 실제 두 위치가 전체 비율을 나눠 가진다.

패딩 마스크가 0으로 만드는 것은 **패딩 key로 향하는 가중치**다. 패딩 위치에서 나온 query도 유효한 key들을 볼 수 있으므로 그 출력 행에 값이 생길 수 있다. 평균과 토큰별 손실에서도 유효 위치를 고르는 이유다.

### 분류 토큰 하나에서 읽는 방법

두 번째 방법은 입력 맨 앞에 학습 가능한 특수 토큰 [CLS]를 붙이는 것이다. 다섯 단어 앞에 하나를 추가하면 인코더를 통과하는 행은 여섯 개다. [CLS]도 매 층에서 다른 토큰의 정보를 읽으며, 마지막에는 이 자리의 벡터 $h_0^{(L)}$ 하나만 분류기에 전달한다.

![[assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig09.png]]
*그림 9. 입력 앞에 추가한 분류 토큰의 마지막 표현을 분류기로 읽는 구조 (36:30)*

평균을 쓰면 마지막의 모든 유효 위치에 같은 비율을 준다. [CLS]를 쓰면 문장 정보를 어디서 얼마나 읽을지가 각 층의 attention과 최종 분류 손실을 통해 학습된다. 강의에서 말하는 전용 자리의 장점은 특정 입력 단어 하나를 문장의 대표로 미리 고르지 않아도 된다는 점이다.

## 여러 헤드와 인코더 블록

### 같은 대명사를 서로 다른 관계로 읽는 헤드

*The animal didn't cross the street because it was too tired.* 여기서 it이 가리키는 대상은 animal이고 그 대상의 상태는 tired다. 화면에서 it을 선택한 채 두 헤드의 선을 비교하면 한 헤드는 animal에, 다른 헤드는 tired에 큰 가중치를 준다. tired를 narrow로 바꾸면 ‘너무 좁은 것’에 해당하는 street가 더 자연스러운 참조 대상이 된다. 강의는 이 문장 변경을 문맥의 효과를 설명하는 사고 실험으로 든다.

![[assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig11.png]]
*그림 11. 대명사 it을 기준으로 두 헤드가 animal과 tired를 서로 다르게 참조하는 예시 (44:17)*

헤드는 같은 입력에서 서로 다른 $W^Q,W^K,W^V$를 배운다. 따라서 같은 it에서 출발해도 헤드마다 점수표가 다르다. 헤드마다 ‘대명사 담당’ 같은 역할을 사람이 지정할 필요가 없다. 헤드 번호를 $r$이라 하면 각 헤드는 독립적으로 $A_r$을 계산하고 이들을 합치는 시점에 출력 투영을 한 번 적용한다.

$$
\begin{aligned}
Q_r &= XW_r^Q,\quad K_r=XW_r^K,\quad V_r=XW_r^V,\\
A_r &= \operatorname{softmax}_{\mathrm{row}}\!\left(
           Q_rK_r^{\mathsf T}/\sqrt{d_k}\right)V_r,\\
H &= \operatorname{Concat}(A_1,\ldots,A_h)W^O .
\end{aligned}
$$

![[assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig12.png]]
*그림 12. 여덟 헤드의 출력을 열 방향으로 이어 붙이고 출력 행렬을 곱하는 과정 (47:45)*

그림의 가로 연결은 **같은 위치에 속한 여러 헤드의 성분**을 옆으로 붙인다는 뜻이다. 예를 들어 문장이 5개 토큰이고 모델 너비가 512, 헤드가 8개, 각 헤드의 value 너비가 64라 하자. 각 헤드의 출력은 5행 64열이다. 이어 붙이면 행은 여전히 5개이고 열만 ${8\times64=512}$개가 된다. 이 예에서 $W^O$는 512행 512열로, 여덟 헤드에서 가져온 성분들을 조합한다. 출력 전후의 너비가 이미 같아도 이 조합에는 학습할 값이 있다.

![[assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig13.png]]
*그림 13. Thinking Machines의 두 토큰에서 여러 헤드의 출력을 만들어 다음 블록에 전달하는 순서 (48:42)*

두 단어 *Thinking Machines*를 사용한 그림도 같은 순서로 읽는다. 왼쪽 입력에는 두 행이 있고 가운데에는 같은 두 행에서 헤드별로 구한 출력이 있다. 오른쪽에서 이를 합친 뒤 다음 블록의 입력으로 보낸다. 문장 하나가 층 밖으로 나갈 때 남는 행 수와 한 층 안에서 병렬로 계산하는 헤드 수를 구분하면 그림을 읽기 쉽다.

### 전체 토큰 쌍을 비교하는 비용

전체 self-attention에서는 각 query가 모든 key에 점수를 매겨 헤드마다 $n^2$개의 비교가 필요하다. 예컨대 128개 토큰이면 점수는 16,384개이고 길이를 256으로 늘리면 65,536개가 된다. 강의는 이 비용에 대응하는 방법들의 차이를 한 장으로 소개한다.

![[assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig14.png]]
*그림 14. 전체 토큰 쌍을 계산하는 방식과 긴 입력을 처리하는 세 가지 대안 (49:40)*

| 방법 | 바뀌는 계산 |
|---|---|
| sparse attention | 주변 위치나 선택한 위치만 연결해 비교할 쌍의 수를 줄인다. |
| FlashAttention | 전체 attention의 결과를 계산하되 GPU에서 연산과 메모리 접근을 효율적으로 구성한다. |
| linear attention | 강의에서 소개한 유형은 softmax 기반 계산을 근사해 길이에 따른 계산량 증가를 줄인다. |

### 토큰 사이의 계산과 한 토큰 안의 계산

attention을 마치면 station 행에는 이미 train 정보가 들어 있다. 이어지는 위치별 순전파 신경망(position-wise FFN)은 **그 한 행의 성분들**을 함께 변환한다. 첫째 선형변환이 중간 표현을 만들고, ReLU가 음수 성분을 0으로 바꾼 뒤, 둘째 선형변환이 모델 너비로 되돌린다. 입력 행을 $u_i$라 하면 다음 식이 된다.

$$
\operatorname{FFN}(u_i)=\max(0,u_iW_1+b_1)W_2+b_2 .
$$

![[assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig15.png]]
*그림 15. 위치별 신경망의 두 선형변환과 한 입력 행에서 한 출력 행을 만드는 행렬곱 (54:07)*

모델 너비를 $d$, 중간 너비를 $f$라 하면 $W_1$은 $d\times f$, $W_2$는 $f\times d$다. $b_1,b_2$는 각 출력 성분에 더하는 편향이다. 중간 너비 $f$를 크게 잡으면 더 많은 성분 조합을 만든 뒤 필요한 것들을 다음 층에 보낼 수 있다. ReLU가 없으면 연속한 두 선형변환과 편향을 하나의 변환으로 합칠 수 있다.

‘위치별’이라는 말은 모든 위치에 **같은** 신경망을 쓰되 각 행을 **독립적으로** 처리한다는 뜻이다. station 행을 처리하는 동안 FFN이 train 행을 다시 읽지는 않는다. 이미 들어온 train 성분은 station의 다른 성분들과 함께 가공된다. 여러 토큰의 정보를 모으는 attention과 역할이 나뉜다.

### 잔차 연결과 정규화

원래 Transformer의 구조도에는 ‘Add & Norm’이 한 블록에 두 번 나타난다. 첫 번째 덧셈은 블록 입력에 multi-head attention 결과를, 두 번째 덧셈은 그 다음 입력에 FFN 결과를 더한다. 각 덧셈 뒤에는 LayerNorm이 있다. 한 블록의 입력을 $X$, 첫 번째 정규화 결과를 $U$, 블록 출력을 $Y$라고 쓰면 구조도의 화살표를 두 줄로 옮길 수 있다.

$$
\begin{aligned}
U &= \operatorname{LayerNorm}\bigl(X+\operatorname{MHA}(X)\bigr),\\
Y &= \operatorname{LayerNorm}\bigl(U+\operatorname{FFN}(U)\bigr).
\end{aligned}
$$

잔차 연결은 하위층을 우회해 입력을 합산 지점까지 전달한다. 입력과 출력의 행 수와 너비가 같아야 같은 위치, 같은 성분끼리 더할 수 있다. 역전파 때도 기울기가 하위층의 변환을 거치지 않고 덧셈에서 입력으로 전달되는 경로가 생긴다.

LayerNorm은 **토큰 하나의 성분들**을 기준으로 크기를 조정한다. 덧셈 뒤 한 행을 $z=(z_1,\ldots,z_d)$라 하면 그 행의 평균 $\mu$와 분산 $\sigma^2$를 구한다. 각 성분에서 평균을 빼고 표준편차에 해당하는 값으로 나눈 뒤, 학습한 성분별 배율 $\gamma_r$과 이동량 $\beta_r$을 적용한다.

$$
\operatorname{LN}(z)_r=\gamma_r
\frac{z_r-\mu}{\sqrt{\sigma^2+\epsilon}}+\beta_r.
$$

예를 들어 한 행이 $(2,4)$이면 평균은 3, 분산은 1이다. 평균을 빼면 $(-1,1)$이 된다. $\gamma=(1,1)$, $\beta=(0,0)$인 경우 작은 양수 $\epsilon$을 고려한 결과도 거의 $(-1,1)$이다. $\epsilon$은 모든 성분이 같아 분산이 0이어도 분모를 양수로 유지한다. 행마다 계산하므로 문장 안의 다른 단어가 이 평균에 섞이지 않는다.

![[assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig16.png]]
*그림 16. attention과 위치별 신경망에 각각 잔차 경로를 둔 인코더 블록의 반복 (56:42)*

원래 인코더는 이 구조의 블록을 6개 쌓는다. ‘같은 블록을 반복한다’는 그림의 표시는 구조가 같다는 뜻이며 각 층에는 자체 가중치가 있다. 첫 층의 query는 입력 임베딩에서 나오고 다음 층의 query는 앞 블록의 정규화까지 마친 출력에서 나온다.

## 입력에 순서를 주는 방법

### 입력을 바꾸면 출력도 따라 움직이는 성질

위치 정보가 없는 전체 self-attention에서 토큰의 순서를 바꾸면 query의 행뿐 아니라 key와 value의 행도 같이 이동한다. 어떤 단어가 읽던 상대와 그 value는 여전히 같은 짝이므로 **그 단어의 출력 벡터도 새 자리로 그대로 이동**한다. RNN은 앞선 시점의 상태를 이어받아 처리하므로 단어가 들어온 순서가 계산 자체에 반영된다. 인코더에서는 순서를 별도로 알려 줄 필요가 있다.

강의의 사자와 바나나 예처럼 두 단어의 자리를 맞바꾸면 누가 무엇을 먹는지가 바뀐다. 그런데 위치 단서 없이 순서만 바꾸면 마지막 행들의 평균은 그대로다. 이 문제를 푸는 곳은 첫 블록의 **입력**이다. 텍스트는 토큰, 이미지는 패치, 오디오는 스펙트로그램의 작은 영역, 시계열은 연속된 값의 구간을 한 벡터로 표현할 수 있다. 여기에 문장이나 배열의 어느 자리에서 온 벡터인지 알려 주는 정보를 더한다.

### 사인과 코사인 식의 두 인덱스

원래 Transformer의 위치 인코딩은 토큰 위치마다 모델 너비와 같은 벡터를 만든다. 위치는 0부터 센다. 아래 식의 $\mathrm{pos}$는 **어느 토큰인가**, $i$는 **그 벡터 안의 몇 번째 성분 쌍인가**를 지정한다. 짝수와 홀수를 따지는 대상은 토큰 위치가 아니라 성분 번호 ${2i}$와 ${2i+1}$이다.

$$
\begin{aligned}
PE_{\mathrm{pos},2i}
&=\sin\!\left(\frac{\mathrm{pos}}{10000^{2i/d_{\mathrm{model}}}}\right),\\
PE_{\mathrm{pos},2i+1}
&=\cos\!\left(\frac{\mathrm{pos}}{10000^{2i/d_{\mathrm{model}}}}\right).
\end{aligned}
$$

![[assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig17.png]]
*그림 17. 토큰 임베딩에 더하는 위치 벡터와 짝수 및 홀수 성분을 정하는 삼각함수 (59:30)*

예를 들어 모델 너비가 4이면 성분 번호는 0, 1, 2, 3이고 쌍 번호는 0, 1이다. 첫 두 성분은 분모가 ${10000^0=1}$이고 뒤의 두 성분은 분모가 ${10000^{2/4}=100}$이다. 같은 쌍의 사인과 코사인은 같은 각도를 받는다.

| 토큰 위치 | 성분 0, 1 | 성분 2, 3 |
|---|---|---|
| 첫 토큰, 위치 0 | $\sin(0),\cos(0)$ = 0, 1 | $\sin(0),\cos(0)$ = 0, 1 |
| 둘째 토큰, 위치 1 | $\sin(1),\cos(1)$ ≈ 0.8415, 0.5403 | $\sin(0.01),\cos(0.01)$ ≈ 0.0100, 0.99995 |
| 셋째 토큰, 위치 2 | $\sin(2),\cos(2)$ ≈ 0.9093, −0.4161 | $\sin(0.02),\cos(0.02)$ ≈ 0.0200, 0.9998 |

표의 각도 단위는 라디안이다. 위치가 한 칸 바뀔 때 첫 쌍의 각도는 1만큼, 다음 쌍의 각도는 0.01만큼 변한다. 그래서 한 행에 빠르게 변하는 신호와 천천히 변하는 신호가 공존한다. 위치 0에서는 모든 각도가 0이므로 첫 행의 성분은 0, 1, 0, 1 순으로 반복된다.

![[assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig18.png]]
*그림 18. 토큰 10개의 위치를 64개 성분으로 나타낸 고정 위치 인코딩 (01:04:48)*

히트맵에서 세로로 한 칸 이동하면 토큰 위치가 바뀌고 가로로 이동하면 같은 토큰 안의 성분이 바뀐다. 위의 작은 그림은 위치 10개와 성분 64개를, 아래의 큰 그림은 위치 128개와 성분 512개를 보여 준다. 같은 열을 아래로 따라가면 위치가 변할 때 그 성분이 얼마나 빨리 진동하는지 읽을 수 있다. 각 성분은 주기 함수이므로 두 위치가 멀수록 **모든 성분의 차이**가 계속 커진다고 해석하면 틀린다. 여러 주파수의 쌍이 함께 위치를 구별한다.

![[assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig19.png]]
*그림 19. 위치 128개와 임베딩 512차원에서 성분마다 달라지는 진동 속도 (01:05:58)*

이제 입력 벡터와 위치 벡터를 **같은 성분끼리 더한다**. 위치 번호가 $t$인 토큰의 임베딩이 $e_t$라면 첫 블록에 들어가는 행은 $x_t=e_t+PE_t$다. *North by Northwest*의 세 단어를 네 성분씩 표현한 화면에서는 입력도 위치 표도 3행 4열이고 덧셈 뒤에도 3행 4열이다. 같은 단어를 다른 위치로 옮기면 단어 임베딩은 같아도 더해지는 행이 달라져 query와 key에 순서 단서가 들어간다.

![[assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig20.png]]
*그림 20. North by Northwest의 세 입력 벡터에 각 위치의 네 성분을 더하는 과정 (01:06:57)*

### 위치 벡터를 학습하는 경우

학습형 위치 임베딩은 위치별 벡터를 담은 표를 초기화하고 과제 손실을 역전파해 표의 값을 갱신한다. 예를 들어 최대 128자리, 모델 너비 512라면 위치 표 하나에 ${128\times512=65{,}536}$개의 학습할 수가 생긴다. 학습이 끝나면 추론할 때는 고정된 표에서 해당 행을 꺼내 더한다.

![[assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig21.png]]
*그림 21. 고정 위치 인코딩과 학습형 위치 임베딩의 파라미터 및 길이 제약 비교 (01:11:49)*

| 비교 기준 | 고정 삼각함수 | 학습형 위치 표 |
|---|---|---|
| 위치 17의 벡터를 얻는 법 | 식에 위치 17과 각 성분 쌍의 번호를 대입한다. | 학습된 표에서 위치 17의 행을 읽는다. |
| 학습 데이터에서 드문 위치 | 같은 식으로 벡터를 정할 수 있다. | 해당 행을 갱신할 기회가 적다. |
| 학습 때보다 긴 입력 | 식을 새 위치에서도 계산할 수 있다. 실제 예측 성능은 별도 문제다. | 표로 정한 최대 위치 바깥에는 조회할 행이 없다. |

강의 끝에서는 입력에 위치 벡터를 더하는 두 방식 외에 attention을 계산할 때 위치 관계를 주는 방법도 소개한다. 예를 들어 RoPE는 query와 key의 성분 쌍을 위치에 따라 회전시켜 두 위치의 차이가 내적에 반영되도록 한다. 이 강의에서 식과 히트맵으로 상세히 전개한 범위는 고정 사인/코사인 방식이다.

![[assets/fairlab-2026-physical-ai-lecture-5-transformer-1/fig22.png]]
*그림 22. 입력에 위치 벡터를 더하는 방법과 attention 내부에서 위치 관계를 반영하는 방법 (01:12:46)*

## 인코더 한 번의 계산을 따라 읽는 표

다섯 토큰, 모델 너비 512, 헤드 8개, 헤드마다 query, key, value 너비 64인 예를 한 문장 기준으로 정리했다. 행 수를 추적하면 **정보를 섞는 단계**와 **문장을 하나의 벡터로 줄이는 단계**를 구별할 수 있다.

| 단계 | 결과의 크기 | station 자리에서 일어나는 일 |
|---|---|---|
| 임베딩과 위치 벡터 덧셈 | ${5\times512}$ | 단어 정보에 다섯 번째 자리의 위치 정보를 더한다. |
| 한 헤드의 query, key, value | 각각 ${5\times64}$ | 같은 입력에서 찾을 정보, 비교할 단서, 보낼 내용을 따로 만든다. |
| 한 헤드의 점수와 가중치 | 각각 ${5\times5}$ | 다섯 번째 행에서 다섯 key의 점수를 구하고 그 행을 정규화한다. |
| 한 헤드의 가중합 | ${5\times64}$ | 다섯 번째 행의 비율대로 다섯 value를 합친다. |
| 여덟 헤드 결합과 출력 투영 | ${5\times512}$ | 서로 다른 관계를 읽은 결과를 한 행에 담는다. |
| 잔차 연결, 정규화, 위치별 신경망, 두 번째 잔차 연결과 정규화 | ${5\times512}$ | 원래 행의 정보를 전달하면서 새 성분 조합을 만든다. 다음 블록도 다섯 행을 받는다. |
| 마지막 층 뒤 유효 토큰 평균 | ${1\times512}$ | 문장 분류를 선택했을 때 비로소 다른 네 행과 평균을 낸다. |

## 핵심 용어

| 용어 | 계산에서 확인할 점 |
|---|---|
| scaled dot-product attention | $d_k$는 한 key의 너비이고 softmax의 분모는 한 query가 보는 모든 key에 걸쳐 계산한다. |
| output projection | $W^O$는 헤드에서 읽은 내용을 다음 하위층이 받을 너비로 조합한다. |
| padding mask | 패딩 key에 해당하는 점수 열을 가려 실제 토큰들만 가중치를 나눠 갖게 한다. |
| position-wise FFN | 같은 신경망을 모든 위치에 쓰고 한 번에 한 행의 성분을 변환한다. |
| sinusoidal positional encoding | 성분의 짝수/홀수 쌍마다 같은 각도로 사인과 코사인을 계산한다. |

## 관련 페이지

- 인코더에서 모든 입력 위치를 참조하는 방식과 디코더에서 미래 위치를 가리는 방식을 그래프로 비교한다. [[llms/perfology-clips-2026-andrej-karpathy-the-future-of|그래프로 보는 Transformer]]
- 같은 가중합을 메모리에서 항목을 읽는 연산으로 설명한다. [[llms/alexwang-2026-you-could-have-invented-transformers|메모리로 이해하는 Transformer]]
