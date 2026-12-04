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

## 한 줄 요약 (One-line Summary)

문장 속 각 토큰이 다른 토큰에서 정보를 읽어 새 벡터를 만드는 계산부터 출발해 여러 헤드, 위치별 신경망, 위치 정보가 Transformer 인코더를 이루는 과정을 설명한다.

## 1. 자료 정보 (Document Information)

최용훈의 AI 강의실에서 2026년 3월 18일 공개한 피지컬AI 5강이다. 강의 길이는 1시간 13분 14초다. 한국어 자동 자막을 시각과 함께 수집했고 수식과 수치는 영상 슬라이드에서 확인했다. 개인 필기에서 다시 짚은 기호와 예제를 위키의 풀이 순서에 반영했다. [강의](https://www.youtube.com/watch?v=i7_VoTFLD8E) / [참고 필기](https://app.notion.com/p/kmyu99/Transformer1-2bd6150bf13c825d843101cabc961fa9)

## 2. 주요 기여 (Key Contributions)

| 구간 | 강의가 연결하는 개념 |
|---|---|
| 00:08~11:32 | 순차 계산의 제약에서 출발해 도서 검색으로 query, key, value의 역할을 구분하고 가중치 행렬로 구현한다. |
| 11:34~29:29 | 토큰 세 개의 내적과 가중합을 구한 뒤 다섯 단어 문장 속 station의 표현이 달라지는 과정을 보인다. |
| 29:30~36:59 | 여러 층의 출력을 문장 분류와 회귀에 쓰는 법, 패딩을 제외할 곳, 분류 토큰의 역할을 설명한다. |
| 37:00~49:49 | 입력 종류별 임베딩, 헤드별 참조 대상, 헤드 출력의 결합을 인코더 구조도와 연결한다. |
| 49:50~57:18 | 위치별 신경망을 행렬곱으로 풀고 잔차 연결, 정규화와 여섯 블록의 적층을 설명한다. |
| 57:19~종료 | 고정 위치 인코딩의 성분을 계산하고 학습형 위치 임베딩의 길이 제약과 비교한다. |

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

self-attention은 한 시퀀스의 각 위치가 같은 시퀀스에서 정보를 읽는 연산이다. query는 현재 위치가 찾는 정보, key는 각 위치가 검색에 제공하는 단서, value는 실제로 전달할 정보다. 세 투영 행렬은 데이터에서 학습하며 한 층의 같은 헤드 안에서 모든 위치에 공유한다.

강의는 세 토큰을 하나씩 그려 계산 순서를 보인다. 첫 query와 각 key의 내적을 구한 다음 key의 차원에 따른 크기 보정과 softmax를 거쳐 세 가중치를 얻는다. 세 value를 이 비율로 더한 뒤 출력 투영을 적용하면 입력 토큰과 같은 너비의 표현이 생긴다. 위치별로 그렸던 계산은 문장 행렬을 사용하면 한꺼번에 실행할 수 있다.

여러 헤드는 같은 입력을 각각 다른 행렬로 투영한다. 각 헤드의 가중합을 이어 붙이고 출력 행렬을 곱하면 토큰마다 벡터 하나가 남는다. 이어지는 위치별 신경망은 한 토큰의 성분을 두 번의 선형변환과 ReLU로 가공한다. 각 하위층 주위에는 입력을 더하는 잔차 연결과 LayerNorm이 있다.

위치 단서가 없는 전체 self-attention은 입력 행을 재배열하면 출력 행도 같은 순서로 재배열된다. 강의는 토큰 임베딩과 같은 크기의 위치 벡터를 더해 순서를 구별한다. 원래 Transformer에서는 사인과 코사인으로 값을 정하고 학습형 방식에서는 위치별 벡터를 과제 손실로 업데이트한다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

| 강의 예시 | 수치 또는 관찰 | 읽는 법 |
|---|---|---|
| 첫 위치의 가중합 | 0.95, 0.02, 0.03 | 세 수의 합은 1이다. 각각 첫째, 둘째, 셋째 value에 곱한다. |
| The train left the station | station의 행에서 train은 0.40, station은 0.45 | 두 단어의 정보를 함께 읽어 문맥 속 station을 표현하는 설명용 수치다. |
| 대명사 it | 한 헤드는 animal, 다른 헤드는 tired에 집중 | 같은 query 위치에도 헤드마다 다른 분포를 만들 수 있다. |
| 패딩과 문장 표현 | 최대 128자리 중 실제 토큰이 30개인 예 | 나머지 98자리를 참조 대상과 평균에서 제외한다. 토큰별 손실에도 유효 위치만 쓴다. |

## 5. 한계와 향후 과제 (Limitations and Future Work)

영상은 인코더를 중심으로 설명한다. 디코더는 전체 구조도에 나타나며 생성 과정을 설명하는 후속 주제로 남는다. 전체 attention은 길이의 제곱에 비례하는 수의 위치 쌍을 취급한다. 강의는 효율화 방법을 한 장으로 소개하고 세부 구현과 성능 실험은 다루지 않는다.

학습형 위치 벡터는 학습 자료에 드문 뒤쪽 위치에서 충분히 갱신되지 않을 수 있다. 고정 삼각함수는 더 긴 위치의 값도 계산할 수 있지만 강의에서 길이별 예측 정확도를 측정하지는 않는다.

## 6. 관련 연구 (Related Work)

원래 Transformer의 인코더 구조도를 따라가며 Jay Alammar의 두 단어 그림으로 헤드의 연결을 설명한다. 같은 위키의 Karpathy 강연은 인코더와 디코더에서 정보가 오가는 방향을 비교한다. [[llms/perfology-clips-2026-andrej-karpathy-the-future-of|그래프로 보는 Transformer]]

## 7. 용어집 (Glossary)

| 용어 | 강의에서의 의미 |
|---|---|
| scaled dot-product attention | query와 key의 내적을 크기 보정하고 정규화해 value를 가중합하는 연산 |
| output projection | 헤드 출력의 성분을 조합해 모델 너비의 벡터를 만드는 학습 행렬곱 |
| padding mask | 패딩이 차지한 key 위치에 attention 가중치가 배정되지 않도록 하는 표시 |
| position-wise FFN | 같은 두 층의 신경망을 각 토큰에 독립적으로 적용하는 부분 |
| sinusoidal positional encoding | 위치와 성분 쌍의 번호로 사인과 코사인 값을 정하는 위치 표현 |

## 8. 그림 후보 (Figure Candidates)

| id | 영상 시각 | 장면 | 추출 방식 | 선정 |
|---|---|---|---|---|
| fig01 | 05:22 | 도서관에서 검색어를 책 제목과 대조하고 해당 책의 본문을 읽는 과정 | keyframe | 본문 수록 |
| fig02 | 11:08 | 토큰 한 개의 투영과 문장 전체의 투영에 같은 가중치 행렬을 쓰는 과정 | keyframe | 본문 수록 |
| fig03 | 14:44 | 첫 토큰의 query를 세 key와 비교해 가중치 세 개를 얻는 단계 | keyframe | 본문 수록 |
| fig04 | 16:53 | 세 value에 각각 0.95, 0.02, 0.03을 곱해 첫 위치의 벡터를 만드는 계산 | keyframe | 본문 수록 |
| fig05 | 19:44 | 두 번째 토큰으로 query를 옮겨도 입력과 출력의 행 수와 너비가 일치하는 구조 | keyframe | 본문 수록 |
| fig06 | 25:50 | station이 train의 정보를 0.40, 자신의 정보를 0.45의 가중치로 읽는 예시 | keyframe | 본문 수록 |
| fig07 | 28:40 | 다섯 토큰의 첫 층 출력을 다음 층 입력으로 전달하는 연결 | keyframe | 본문 수록 |
| fig08 | 31:42 | 마지막 층의 유효 토큰을 평균 내고 분류기나 회귀기에 연결하는 구조 | keyframe | 본문 수록 |
| fig09 | 36:30 | 입력 앞에 추가한 분류 토큰의 마지막 표현을 분류기로 읽는 구조 | keyframe | 본문 수록 |
| fig10 | 39:23 | 텍스트와 이미지, 오디오 등에서 입력 임베딩을 만드는 단위와 인코더의 위치 | keyframe | 본문 수록 |
| fig11 | 44:17 | 대명사 it을 기준으로 두 헤드가 animal과 tired를 서로 다르게 참조하는 예시 | keyframe | 본문 수록 |
| fig12 | 47:45 | 여덟 헤드의 출력을 열 방향으로 이어 붙이고 출력 행렬을 곱하는 과정 | keyframe | 본문 수록 |
| fig13 | 48:42 | Thinking Machines의 두 토큰에서 여러 헤드의 출력을 만들어 다음 블록에 전달하는 순서 | keyframe | 본문 수록 |
| fig14 | 49:40 | 전체 토큰 쌍을 계산하는 방식과 긴 입력을 처리하는 세 가지 대안 | keyframe | 본문 수록 |
| fig15 | 54:07 | 위치별 신경망의 두 선형변환과 한 입력 행에서 한 출력 행을 만드는 행렬곱 | keyframe | 본문 수록 |
| fig16 | 56:42 | attention과 위치별 신경망에 각각 잔차 경로를 둔 인코더 블록의 반복 | keyframe | 본문 수록 |
| fig17 | 59:30 | 토큰 임베딩에 더하는 위치 벡터와 짝수 및 홀수 성분을 정하는 삼각함수 | keyframe | 본문 수록 |
| fig18 | 01:04:48 | 토큰 10개의 위치를 64개 성분으로 나타낸 고정 위치 인코딩 | keyframe | 본문 수록 |
| fig19 | 01:05:58 | 위치 128개와 임베딩 512차원에서 성분마다 달라지는 진동 속도 | keyframe | 본문 수록 |
| fig20 | 01:06:57 | North by Northwest의 세 입력 벡터에 각 위치의 네 성분을 더하는 과정 | keyframe | 본문 수록 |
| fig21 | 01:11:49 | 고정 위치 인코딩과 학습형 위치 임베딩의 파라미터 및 길이 제약 비교 | keyframe | 본문 수록 |
| fig22 | 01:12:46 | 입력에 위치 벡터를 더하는 방법과 attention 내부에서 위치 관계를 반영하는 방법 | keyframe | 본문 수록 |
