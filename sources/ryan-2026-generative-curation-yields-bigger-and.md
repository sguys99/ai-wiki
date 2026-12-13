---
title: "Generative Curation Yields Bigger and Better Data for Pretraining LLMs"
type: paper
authors: "Michael J. Ryan, William Held, Suhas Kotha, Yejin Choi, Diyi Yang, Percy Liang"
year: 2026
arxiv_id: "2612.02061"
url: "https://arxiv.org/pdf/2612.02061"
category: llms
raw_path: /Users/kmyu/Desktop/project/ai-wiki/raw/papers/ryan-2026-generative-curation-yields-bigger-and.pdf
raw_filename: "ryan-2026-generative-curation-yields-bigger-and.pdf"
source_collection: external
tags: [llms, pre-training, data-curation, common-crawl, distillation, atlantic-cc]
figures:
  - id: fig01
    label: Figure 1
    kind: figure
    file: assets/ryan-2026-generative-curation-yields-bigger-and/fig01.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/fig01.png
    page: 1
    bbox_norm: [0.199,0.6591,0.801,0.8585]
    strategy: caption-region
    curated: true
    caption: "기존 웹 정제 절차와 두 GC 방식의 구조 및 토큰 수에 따른 검증 손실"
  - id: fig02
    label: Figure 2
    kind: figure
    file: assets/ryan-2026-generative-curation-yields-bigger-and/fig02.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/fig02.png
    page: 2
    bbox_norm: [0.1648,0.2786,0.8336,0.4863]
    strategy: caption-region
    curated: true
    caption: "수학 문서를 버리거나 코드 일부를 지우는 규칙과 원문 구조를 보존하는 GC-LLM의 비교"
  - id: fig03
    label: Figure 3
    kind: figure
    file: assets/ryan-2026-generative-curation-yields-bigger-and/fig03.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/fig03.png
    page: 5
    bbox_norm: [0.4802,0.3624,0.8338,0.5326]
    strategy: manual
    curated: true
    caption: "분류기별 처리량과 GC-LLM의 문서 선별 결정을 재현한 F1"
  - id: fig04
    label: Figure 4
    kind: figure
    file: assets/ryan-2026-generative-curation-yields-bigger-and/fig04.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/fig04.png
    page: 7
    bbox_norm: [0.1667,0.0958,0.8333,0.2943]
    strategy: caption-region
    curated: true
    caption: "Olmix로 혼합 비율을 조정한 뒤 모델 크기와 학습 토큰 수에 따라 달라지는 bpb"
  - id: fig05
    label: Figure 5
    kind: figure
    file: assets/ryan-2026-generative-curation-yields-bigger-and/fig05.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/fig05.png
    page: 8
    bbox_norm: [0.1667,0.0951,0.8332,0.2402]
    strategy: caption-region
    curated: false
    caption: "약 10억 파라미터 모델에서 분야별로 혼합 비율을 맞춘 MMLU 정답 선택지의 로그 확률"
  - id: fig06
    label: Figure 6
    kind: figure
    file: assets/ryan-2026-generative-curation-yields-bigger-and/fig06.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/fig06.png
    page: 9
    bbox_norm: [0.199,0.0959,0.8004,0.2728]
    strategy: caption-region
    curated: false
    caption: "코퍼스별 여섯 주제군의 토큰 비중과 전체 토큰 수"
  - id: fig07
    label: Figure 7
    kind: figure
    file: assets/ryan-2026-generative-curation-yields-bigger-and/fig07.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/fig07.png
    page: 24
    bbox_norm: [0.2257,0.0958,0.7773,0.3244]
    strategy: caption-region
    curated: false
    caption: "GC-LLM의 문서 선별과 구간별 본문 추출 및 오류 수정 절차"
  - id: fig08
    label: Figure 8
    kind: figure
    file: assets/ryan-2026-generative-curation-yields-bigger-and/fig08.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/fig08.png
    page: 35
    bbox_norm: [0.1667,0.2872,0.8333,0.4809]
    strategy: caption-region
    curated: true
    caption: "코퍼스 고유의 혼합 비율로 학습한 모델의 Olmix 평가 결과"
  - id: fig09
    label: Figure 9
    kind: figure
    file: assets/ryan-2026-generative-curation-yields-bigger-and/fig09.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/fig09.png
    page: 37
    bbox_norm: [0.1667,0.1559,0.8333,0.3786]
    strategy: caption-region
    curated: false
    caption: "본문 추출기를 고정하고 문서 필터를 바꾼 실험"
  - id: fig10
    label: Figure 10
    kind: figure
    file: assets/ryan-2026-generative-curation-yields-bigger-and/fig10.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/fig10.png
    page: 37
    bbox_norm: [0.1667,0.5644,0.8333,0.7871]
    strategy: caption-region
    curated: true
    caption: "GC-LLM이 선택한 문서에서 본문 추출기만 바꾼 실험"
  - id: fig11
    label: Figure 11
    kind: figure
    file: assets/ryan-2026-generative-curation-yields-bigger-and/fig11.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/fig11.png
    page: 38
    bbox_norm: [0.1667,0.1671,0.8333,0.3617]
    strategy: caption-region
    curated: false
    caption: "Olmix로 비율을 조정한 코퍼스의 Uncheatable Eval 결과"
  - id: fig12
    label: Figure 12
    kind: figure
    file: assets/ryan-2026-generative-curation-yields-bigger-and/fig12.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/fig12.png
    page: 38
    bbox_norm: [0.1667,0.4527,0.833,0.599]
    strategy: caption-region
    curated: false
    caption: "1억 5,700만 파라미터 모델에서 분야별로 최적화한 MMLU 정답 선택지의 로그 확률"
  - id: fig13
    label: Figure 13
    kind: figure
    file: assets/ryan-2026-generative-curation-yields-bigger-and/fig13.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/fig13.png
    page: 40
    bbox_norm: [0.1667,0.0997,0.8333,0.3044]
    strategy: caption-region
    curated: false
    caption: "공개본에서 뽑은 DCLM과 Nemotron-CC를 포함한 Olmix 비교"
  - id: fig14
    label: Figure 14
    kind: figure
    file: assets/ryan-2026-generative-curation-yields-bigger-and/fig14.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/fig14.png
    page: 40
    bbox_norm: [0.1667,0.3916,0.8333,0.5924]
    strategy: caption-region
    curated: false
    caption: "공개본에서 뽑은 두 코퍼스와 GC 방식의 Uncheatable Eval 비교"
  - id: fig15
    label: Figure 15
    kind: figure
    file: assets/ryan-2026-generative-curation-yields-bigger-and/fig15.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/fig15.png
    page: 40
    bbox_norm: [0.1667,0.6381,0.8333,0.8269]
    strategy: caption-region
    curated: false
    caption: "공개본의 원래 혼합 비율을 유지했을 때의 Olmix 성능"
  - id: fig16
    label: Figure 16
    kind: figure
    file: assets/ryan-2026-generative-curation-yields-bigger-and/fig16.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/fig16.png
    page: 41
    bbox_norm: [0.1667,0.2968,0.8333,0.4893]
    strategy: caption-region
    curated: false
    caption: "엄격한 단일 명세와 두 단계 명세로 만든 코퍼스의 학습 곡선"
  - id: fig17
    label: Figure 17
    kind: figure
    file: assets/ryan-2026-generative-curation-yields-bigger-and/fig17.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/fig17.png
    page: 43
    bbox_norm: [0.3284,0.3394,0.6716,0.5222]
    strategy: caption-region
    curated: false
    caption: "웹 아카이브 파일 100개에서 학습량에 따라 바뀌는 최적 선별 기준"
  - id: fig18
    label: Figure 18
    kind: figure
    file: assets/ryan-2026-generative-curation-yields-bigger-and/fig18.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/fig18.png
    page: 43
    bbox_norm: [0.1667,0.6116,0.8333,0.7756]
    strategy: caption-region
    curated: false
    caption: "모델 크기와 연산 예산별로 예측한 최적 명세의 적용 범위"
  - id: tab01
    label: Table 1
    kind: table
    file: assets/ryan-2026-generative-curation-yields-bigger-and/tab01.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/tab01.png
    page: 4
    bbox_norm: [0.5031,0.1864,0.8333,0.3989]
    strategy: table-region
    curated: false
    caption: "모델별 기사 추출 F1과 원문 보존율 및 명세 준수율"
  - id: tab02
    label: Table 2
    kind: table
    file: assets/ryan-2026-generative-curation-yields-bigger-and/tab02.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/tab02.png
    page: 8
    bbox_norm: [0.1667,0.2972,0.8334,0.4804]
    strategy: table-region
    curated: false
    caption: "두 벤치마크의 추출 성능과 저자 표시, 코드, 수식, 표의 보존 비율"
  - id: tab03
    label: Table 3
    kind: table
    file: assets/ryan-2026-generative-curation-yields-bigger-and/tab03.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/tab03.png
    page: 9
    bbox_norm: [0.5549,0.7542,0.8333,0.8308]
    strategy: table-region
    curated: false
    caption: "같은 문서 1,000건을 추출하거나 다시 썼을 때 문서 사이의 반복 점수"
  - id: tab04
    label: Table 4
    kind: table
    file: assets/ryan-2026-generative-curation-yields-bigger-and/tab04.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/tab04.png
    page: 10
    bbox_norm: [0.5549,0.1389,0.8333,0.2868]
    strategy: table-region
    curated: false
    caption: "추출 방식별 환각의 심각도와 공백 오류가 나타난 페이지 비율"
  - id: tab05
    label: Table 5
    kind: table
    file: assets/ryan-2026-generative-curation-yields-bigger-and/tab05.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/tab05.png
    page: 24
    bbox_norm: [0.1667,0.4442,0.8336,0.6547]
    strategy: table-region
    curated: false
    caption: "추출 실패를 판정하는 네 가지 조건과 각각의 수정 방법"
  - id: tab06
    label: Table 6
    kind: table
    file: assets/ryan-2026-generative-curation-yields-bigger-and/tab06.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/tab06.png
    page: 31
    bbox_norm: [0.2151,0.6833,0.7849,0.8561]
    strategy: table-region
    curated: false
    caption: "분류기 구조별 파라미터 수와 처리량 및 선별 F1"
  - id: tab07
    label: Table 7
    kind: table
    file: assets/ryan-2026-generative-curation-yields-bigger-and/tab07.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/tab07.png
    page: 32
    bbox_norm: [0.2052,0.2374,0.7948,0.6136]
    strategy: manual
    curated: false
    caption: "입력 형식과 학습 문서 수 및 입력 길이에 따른 분류기 성능"
  - id: tab08
    label: Table 8
    kind: table
    file: assets/ryan-2026-generative-curation-yields-bigger-and/tab08.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/tab08.png
    page: 36
    bbox_norm: [0.2344,0.2803,0.7656,0.451]
    strategy: table-region
    curated: false
    caption: "모델 규모와 학습량에 맞춘 AdamH 설정"
  - id: tab09
    label: Table 9
    kind: table
    file: assets/ryan-2026-generative-curation-yields-bigger-and/tab09.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/tab09.png
    page: 39
    bbox_norm: [0.2176,0.1594,0.7824,0.2694]
    strategy: table-region
    curated: false
    caption: "공개본에서 골라낸 토큰 수와 같은 웹 아카이브를 다시 처리해 얻은 토큰 수"
  - id: tab10
    label: Table 10
    kind: table
    file: assets/ryan-2026-generative-curation-yields-bigger-and/tab10.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/tab10.png
    page: 42
    bbox_norm: [0.1662,0.3084,0.8338,0.3916]
    strategy: manual
    curated: false
    caption: "코드와 수학 및 의학 데이터로 추가 학습한 Qwen3의 평가 점수 변화"
  - id: tab11
    label: Table 11
    kind: table
    file: assets/ryan-2026-generative-curation-yields-bigger-and/tab11.png
    raw: raw/papers/ryan-2026-generative-curation-yields-bigger-and-figures/tab11.png
    page: 45
    bbox_norm: [0.3789,0.2374,0.6211,0.43]
    strategy: table-region
    curated: false
    caption: "선별 기준별 scaling law 추정 계수와 적합도"
---

## 한 줄 요약 (One-line Summary)

GC-LLM은 자연어 명세에 따라 웹 문서를 고르고 본문을 추출한다. 저자들은 이 절차를 소형 분류기와 규칙 기반 추출기로 구현한 GC-Cascade로 17조 1,000억 토큰의 Atlantic-CC를 구축했다.

## 1. 자료 정보 (Document Information)

| 항목 | 내용 |
|---|---|
| 논문 | [Generative Curation Yields Bigger and Better Data for Pretraining LLMs](https://arxiv.org/pdf/2612.02061) |
| 저자 | Michael J. Ryan, William Held, Suhas Kotha, Yejin Choi, Diyi Yang, Percy Liang |
| 소속과 버전 | Stanford University, Open Athena. arXiv 2612.02061v1, 2026년 12월 1일, 45쪽 |
| 자료 범위 | 본문 1~10쪽, 재현 정보와 부록 11~45쪽. 영어 웹 문서와 소스 코드를 대상으로 한다 |
| 논문에 기재된 공개 경로 | [Atlantic-CC](https://huggingface.co/datasets/commoncrawl/atlantic-cc-v1.0), [데이터 구축 코드](https://github.com/marin-community/atlantic-cc), [실험 코드](https://github.com/marin-community/generative-curation) |

## 2. 주요 기여 (Key Contributions)

pre-training은 대규모 데이터로 언어 모델의 기반 능력을 학습하는 단계다. 웹에서 데이터를 수집할 때 한 단어로 된 줄을 지우면 코드 한 줄이 사라지고 반복 문자열을 거르면 수식이 많은 문서 전체가 사라질 수 있다(그림 2).

- 저자들은 방문자가 읽을 글을 선별하는 기준과 HTML에서 글의 구조를 복원하는 기준을 별도의 자연어 명세로 작성했다.
- 동일한 웹 아카이브를 각 방법으로 처리한 뒤 학습용 문서 집합인 코퍼스마다 주제와 품질별 샘플링 비율을 따로 최적화했다. 따라서 여러 주제를 보존하는 효과와 특정 평가에 맞춰 비율을 바꾸는 효과를 구분할 수 있다.
- 선별 결과를 세 분류기로 재현하고 추출 결과를 Rust 프로그램으로 근사했다. 전체 Common Crawl을 처리한 결과와 고정 표본에서 학습 효과를 비교한 결과를 따로 보고했다.

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

### 명세에 따라 문서를 처리하는 모델

distillation은 큰 모델의 출력을 작은 모델이 재현하도록 학습하는 방법이다. 저자들은 40개 지시를 조합한 명세 127종으로 GPT-OSS-120B가 처리한 문서 8만 4,389건을 사용했다. 2023년 이후 문서를 골라 2013~2022년의 비교 표본과 시기를 분리했다(부록 C).

| 구분 | 절차와 측정값 |
|---|---|
| 모델 선택 | 기사 124건과 자체 평가 280쌍에서 Qwen3-8B의 기사 토큰 F1은 학습 전 0.907에서 0.930으로, 원문 보존율은 82.5%에서 90.0%로, 명세 준수율은 80.0%에서 90.0%로 올랐다(표 1) |
| 선별 | Resiliparse가 만든 일반 텍스트를 최대 2만 4,000토큰까지 읽고 추론에 4,000토큰을 배정한다. 완결된 짧은 답변과 코드는 남기고 링크 목록이나 로그인 화면은 제외한다 |
| 추출 | 선별을 통과한 문서는 HTML 본문을 1만 8,000토큰씩 나눠 Markdown으로 옮긴다. 코드 블록과 표의 행, 수식 안에서는 자르지 않는다. 보존 문서당 평균 호출은 3.05회다 |
| 명세 검증 | 사람의 판정이 있는 1,934건 중 585건을 평가용으로 남겼다. 선별 정확도는 93.4%였고 특히 우수하다고 표시한 30건을 모두 보존했다(3.3절) |

### 대규모 처리를 위한 분류와 추출

GC-LLM이 약 4억 7,400만 페이지를 처리한 결과를 학습에 이용했다. 분류기는 비용이 작은 순서로 문서를 처리하며 마지막 단계에는 앞 단계에서 판단이 불확실한 문서만 전달한다(4절, 부록 E와 F).

| 구성 요소 | 학습과 적용 |
|---|---|
| FastText | 웹 아카이브 파일 640개에서 뽑은 텍스트로 학습한다. CPU에서 전체의 58%를 다음 단계로 보낸다 |
| Pooled Transformer | 파라미터 2,590만 개로 약 9,000만 페이지에서 학습했다. 8,192토큰을 64개씩 묶어 벡터 128개로 줄인다. 통과한 입력 중 35%를 마지막 단계로 보낸다 |
| Ettin-68M | 파라미터 6,840만 개의 ModernBERT 변형으로 앞의 2,048토큰을 읽는다 |
| 본문 추출기 | Resiliparse를 Rust로 옮기고 179회 수정과 평가를 거쳤다. 별도 시험 문서 1,000건에서 Qwen3-8B와의 ROUGE-5 F1이 0.625에서 0.707로 올랐다 |

분류 결과의 94.6%가 GC-LLM과 일치했다. 선별 F1은 0.871이며 그림 3에서 보고한 처리량은 GC-LLM의 921배다. 부록 F의 전체 웹 분류 연산량 추정치 5.3 × 10²¹ FLOPs에는 CPU의 HTML 처리와 추출 비용이 빠져 있다. 구축과 첫 실행을 합친 추정치는 약 5 × 10²² FLOPs다.

### 학습 조건

DCLM 400M-1x의 웹 아카이브 파일 1만 364개에서 각 절차를 재현했다. GC 두 방식과 필터 없는 Resiliparse에는 중복 제거와 평가 문서 중복 검사를 적용했다. 나머지 방법은 각자의 중복 제거 절차를 유지하고 같은 평가 문서 검사를 추가하지 않았다(5.1절).

Olmix는 코퍼스를 24개 주제와 5개 품질 구간으로 나누고 363개 소형 모델의 성능을 바탕으로 혼합 비율을 정한다. 저자들은 세 모델 크기와 12개 연산 예산에 걸쳐 500개가 넘는 모델을 학습했다. bits per byte는 평가 텍스트 1바이트를 예측하는 데 필요한 평균 비트 수로, 이하 bpb로 표기하며 낮을수록 좋다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

| 고정 표본에서 얻은 코퍼스 | 토큰 수 | 비교 조건 |
|---|---:|---|
| FineWeb-Edu | 39억 | 양이 적어서 혼합 비율 조정에서 제외 |
| DCLM | 95억 | 작은 학습 예산에서 유리 |
| FineWeb | 448억 | 코드를 거르는 영향으로 그림 4에서 제외 |
| Nemotron-CC | 952억 | 합성 문서를 제외하면 692억 |
| GC-LLM | 1,283억 | DCLM의 13.5배, Nemotron-CC의 약 1.3배 |
| GC-Cascade | 1,035억 | DCLM의 약 10.9배 |
| Resiliparse | 3,875억 | 문서 선별 없음 |

Olmix 51개 과제에서 혼합 비율을 조정한 뒤 관측한 최저 bpb는 1억 5,700만 파라미터에서 GC-LLM이, 9억 9,800만과 29억 파라미터에서 GC-Cascade가 기록했다(그림 4). 초록은 GC-LLM의 bpb가 DCLM과 Nemotron-CC 대비 최대 12.9% 낮았고 뒤의 두 모델 크기에서 GC-Cascade의 최저 bpb가 GC-LLM보다 5.3~9.1% 낮았다고 보고한다.

29억 파라미터 모델에서 GC-Cascade의 최저 Olmix bpb 개선 폭은 5.2절에서 최대 14.6%, 서론과 결론에서 최대 36.3%다. 두 범위 모두 최솟값은 7.6%다. 원문에서 각 상한의 비교 대상을 특정하기 어려우므로 비교군을 명시한 부록 L의 결과와 구분한다.

ablation은 구성 요소 하나를 바꿔 결과에 미친 영향을 재는 실험이다. 부록 H와 J는 혼합 비율과 문서 선별, 추출기를 각각 바꿨다.

| 비교 | 결과 |
|---|---|
| 원래 비율로 학습 | 크기와 예산이 같은 25쌍에서 DCLM의 bpb가 GC-Cascade보다 평균 0.014만큼 낮았다. 혼합 비율 조정에 따른 평균 감소율은 각각 4.8%, 8.0%였다 |
| 추출기를 고정 | 두 GC 필터의 성능이 비슷했고 둘 다 필터 없는 비교군보다 좋았다 |
| 선별 문서와 혼합 비율을 고정 | 29억 모델의 6개 예산 모두에서 규칙 기반 추출기의 bpb가 LLM 추출기보다 낮았다. 평균 차이는 0.080 bpb로 6.1%에 해당한다 |
| 공개본을 고정 표본으로 제한 | 29억 모델에서 GC-Cascade의 최저 Olmix bpb가 DCLM 공개본보다 9.3%, Nemotron-CC 공개본보다 17.5% 낮았다(부록 L) |

표 2의 자체 평가 412건에서 GC-Cascade의 추출 F1은 0.828이었다. WebMainBench 7,809건에서는 MinerU-HTML이 0.900으로 GC-Cascade의 0.696을 앞섰다. 공통 문서 1,000건에서 Qwen3-8B의 문서 간 반복 점수는 원문 추출 시 2.66이었고 문답 형식으로 다시 쓸 때 8.82였다(표 3).

## 5. 한계와 향후 과제 (Limitations and Future Work)

- 공통 표본 1,000건에서 심각한 환각이 있는 비율은 Qwen3-8B 1.6%, GC-Cascade 0.1%였다. 공백 오류는 각각 4.0%, 17.8%였다(표 4). 모델이 명세와 무관하게 추출을 거절한 사례도 있다.
- 명세를 바꾸면 약 9,000만 건에 새 판정을 내리고 분류기를 다시 학습해야 한다. 예상 비용은 약 8 × 10²¹ FLOPs다. 추출 규칙을 바꾸면 프로그램도 수정해야 한다.
- 부록 N의 140억 파라미터 모델에서 HumanEval 개선 폭 23.1%p 중 약 18%p는 코드 블록 표시가 채점에 미친 영향이다. 부록 O의 전체 웹 최적 선별 기준은 소규모 실험 299회의 결과로 추정했다.

## 6. 관련 연구 (Related Work)

FineWeb-Edu는 교육적 가치를 점수화하고 WRAP은 웹 문서를 새 문체로 다시 쓴다. ReScraper는 전처리한 페이지에서 줄별 편집 동작을 예측한다. GC-LLM은 문서 전체를 남길지 먼저 판단하고 통과한 문서의 HTML에서 본문 형식을 복원한다(2절).

## 7. 용어집 (Glossary)

| 용어 | 뜻 |
|---|---|
| GC-LLM | 자연어 명세를 따르는 LLM이 문서 선별과 본문 추출을 맡는 방식 |
| GC-Cascade | 고정된 명세의 판단을 분류기 세 개와 수정한 Resiliparse로 재현하는 방식 |
| Atlantic-CC | 전체 Common Crawl에 GC-Cascade를 적용해 만든 코퍼스 |
| Olmix | 여러 혼합 비율로 학습한 소형 모델의 점수를 이용해 과제별 학습 데이터 비율을 정하는 방법 |
| Reader test | 방문자가 페이지의 글을 읽으러 왔는지 다른 곳으로 이동하기 위해 훑어보는지를 기준으로 삼는 선별 규칙 |

## 8. 그림 후보 (Figure Candidates)

| id | page | caption | strategy | 추천 |
|---|---|---|---|---|
| fig01 | 1 | 기존 웹 정제 절차와 두 GC 방식의 구조 및 토큰 수에 따른 검증 손실 | caption-region | ★ wiki 권장 |
| fig02 | 2 | 수학 문서를 버리거나 코드 일부를 지우는 규칙과 원문 구조를 보존하는 GC-LLM의 비교 | caption-region | ★ wiki 권장 |
| fig03 | 5 | 분류기별 처리량과 GC-LLM의 문서 선별 결정을 재현한 F1 | manual | ★ wiki 권장 |
| fig04 | 7 | Olmix로 혼합 비율을 조정한 뒤 모델 크기와 학습 토큰 수에 따라 달라지는 bpb | caption-region | ★ wiki 권장 |
| fig05 | 8 | 약 10억 파라미터 모델에서 분야별로 혼합 비율을 맞춘 MMLU 정답 선택지의 로그 확률 | caption-region | 보관 |
| fig06 | 9 | 코퍼스별 여섯 주제군의 토큰 비중과 전체 토큰 수 | caption-region | 보관 |
| fig07 | 24 | GC-LLM의 문서 선별과 구간별 본문 추출 및 오류 수정 절차 | caption-region | 보관 |
| fig08 | 35 | 코퍼스 고유의 혼합 비율로 학습한 모델의 Olmix 평가 결과 | caption-region | ★ wiki 권장 |
| fig09 | 37 | 본문 추출기를 고정하고 문서 필터를 바꾼 실험 | caption-region | 보관 |
| fig10 | 37 | GC-LLM이 선택한 문서에서 본문 추출기만 바꾼 실험 | caption-region | ★ wiki 권장 |
| fig11 | 38 | Olmix로 비율을 조정한 코퍼스의 Uncheatable Eval 결과 | caption-region | 보관 |
| fig12 | 38 | 1억 5,700만 파라미터 모델에서 분야별로 최적화한 MMLU 정답 선택지의 로그 확률 | caption-region | 보관 |
| fig13 | 40 | 공개본에서 뽑은 DCLM과 Nemotron-CC를 포함한 Olmix 비교 | caption-region | 보관 |
| fig14 | 40 | 공개본에서 뽑은 두 코퍼스와 GC 방식의 Uncheatable Eval 비교 | caption-region | 보관 |
| fig15 | 40 | 공개본의 원래 혼합 비율을 유지했을 때의 Olmix 성능 | caption-region | 보관 |
| fig16 | 41 | 엄격한 단일 명세와 두 단계 명세로 만든 코퍼스의 학습 곡선 | caption-region | 보관 |
| fig17 | 43 | 웹 아카이브 파일 100개에서 학습량에 따라 바뀌는 최적 선별 기준 | caption-region | 보관 |
| fig18 | 43 | 모델 크기와 연산 예산별로 예측한 최적 명세의 적용 범위 | caption-region | 보관 |
| tab01 | 4 | 모델별 기사 추출 F1과 원문 보존율 및 명세 준수율 | table-region | 보관 |
| tab02 | 8 | 두 벤치마크의 추출 성능과 저자 표시, 코드, 수식, 표의 보존 비율 | table-region | 보관 |
| tab03 | 9 | 같은 문서 1,000건을 추출하거나 다시 썼을 때 문서 사이의 반복 점수 | table-region | 보관 |
| tab04 | 10 | 추출 방식별 환각의 심각도와 공백 오류가 나타난 페이지 비율 | table-region | 보관 |
| tab05 | 24 | 추출 실패를 판정하는 네 가지 조건과 각각의 수정 방법 | table-region | 보관 |
| tab06 | 31 | 분류기 구조별 파라미터 수와 처리량 및 선별 F1 | table-region | 보관 |
| tab07 | 32 | 입력 형식과 학습 문서 수 및 입력 길이에 따른 분류기 성능 | manual | 보관 |
| tab08 | 36 | 모델 규모와 학습량에 맞춘 AdamH 설정 | table-region | 보관 |
| tab09 | 39 | 공개본에서 골라낸 토큰 수와 같은 웹 아카이브를 다시 처리해 얻은 토큰 수 | table-region | 보관 |
| tab10 | 42 | 코드와 수학 및 의학 데이터로 추가 학습한 Qwen3의 평가 점수 변화 | manual | 보관 |
| tab11 | 45 | 선별 기준별 scaling law 추정 계수와 적합도 | table-region | 보관 |
