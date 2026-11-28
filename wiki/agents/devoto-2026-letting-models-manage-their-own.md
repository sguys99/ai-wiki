---
title: "Letting Models Manage Their Own Context: Where We Stand"
type: paper
year: 2026
category: agents
authors: "Alessio Devoto, Avinash Vem, Tara Safavi, Sanjay Kariyappa, Yu-Hsuan Tseng, Paul Furgale, Ricardo Silveira Cabral"
arxiv_id: "2611.34147"
url: "https://arxiv.org/abs/2611.34147"
raw_path: raw/papers/devoto-2026-letting-models-manage-their-own.pdf
raw_filename: devoto-2026-letting-models-manage-their-own.pdf
source_collection: external
tags: [agents, context-engineering, inference]
source: devoto-2026-letting-models-manage-their-own.md
figures:
  - id: fig01
    label: "Figure 1"
    kind: "figure"
    file: "assets/devoto-2026-letting-models-manage-their-own/fig01.png"
    raw: "raw/papers/devoto-2026-letting-models-manage-their-own-figures/fig01.png"
    page: 2
    bbox_norm: [0.0819,0.0879,0.9201,0.3893]
    strategy: "manual"
    caption: "실행 환경이 오래된 기록을 요약하는 방식과 모델이 요약할 구간을 고르는 방식"
    curated: true
  - id: fig03
    label: "Figure 3"
    kind: "figure"
    file: "assets/devoto-2026-letting-models-manage-their-own/fig03.png"
    raw: "raw/papers/devoto-2026-letting-models-manage-their-own-figures/fig03.png"
    page: 4
    bbox_norm: [0.0819,0.0879,0.9201,0.5298]
    strategy: "manual"
    caption: "문서 조사에서 요청당 입력 한도에 따른 네 모델의 정답률"
    curated: true
  - id: fig04
    label: "Figure 4"
    kind: "figure"
    file: "assets/devoto-2026-letting-models-manage-their-own/fig04.png"
    raw: "raw/papers/devoto-2026-letting-models-manage-their-own-figures/fig04.png"
    page: 5
    bbox_norm: [0.0819,0.2542,0.9201,0.6963]
    strategy: "manual"
    caption: "기계학습 경진대회에서 입력 한도에 따른 평균 순위 백분위"
    curated: true
  - id: fig05
    label: "Figure 5"
    kind: "figure"
    file: "assets/devoto-2026-letting-models-manage-their-own/fig05.png"
    raw: "raw/papers/devoto-2026-letting-models-manage-their-own-figures/fig05.png"
    page: 6
    bbox_norm: [0.2537,0.0939,0.7463,0.2816]
    strategy: "caption-region"
    caption: "모델이 한 번이라도 기록을 요약한 과제의 비율"
    curated: true
  - id: fig06
    label: "Figure 6"
    kind: "figure"
    file: "assets/devoto-2026-letting-models-manage-their-own/fig06.png"
    raw: "raw/papers/devoto-2026-letting-models-manage-their-own-figures/fig06.png"
    page: 7
    bbox_norm: [0.0819,0.1437,0.9201,0.4106]
    strategy: "manual"
    caption: "요약 전후의 입력 길이 비율과 요약 뒤 원본을 다시 읽은 비율"
    curated: true
  - id: fig07
    label: "Figure 7"
    kind: "figure"
    file: "assets/devoto-2026-letting-models-manage-their-own/fig07.png"
    raw: "raw/papers/devoto-2026-letting-models-manage-their-own-figures/fig07.png"
    page: 7
    bbox_norm: [0.0819,0.6129,0.9201,0.8059]
    strategy: "manual"
    caption: "입력 한도에 가까워졌다는 첫 경고를 받은 뒤 모델별 대응"
    curated: true
  - id: fig08
    label: "Figure 8"
    kind: "figure"
    file: "assets/devoto-2026-letting-models-manage-their-own/fig08.png"
    raw: "raw/papers/devoto-2026-letting-models-manage-their-own-figures/fig08.png"
    page: 8
    bbox_norm: [0.0819,0.0879,0.9201,0.533]
    strategy: "manual"
    caption: "요약 시점에 관한 지시 유무에 따라 첫 요약 때까지 사용한 공간"
    curated: true
  - id: fig09
    label: "Figure 9"
    kind: "figure"
    file: "assets/devoto-2026-letting-models-manage-their-own/fig09.png"
    raw: "raw/papers/devoto-2026-letting-models-manage-their-own-figures/fig09.png"
    page: 9
    bbox_norm: [0.0819,0.0879,0.9201,0.3604]
    strategy: "manual"
    caption: "문서 조사에서 Kimi K3의 누적 입력 토큰 수와 정답률"
    curated: true
  - id: fig10
    label: "Figure 10"
    kind: "figure"
    file: "assets/devoto-2026-letting-models-manage-their-own/fig10.png"
    raw: "raw/papers/devoto-2026-letting-models-manage-their-own-figures/fig10.png"
    page: 10
    bbox_norm: [0.0819,0.2388,0.9201,0.6967]
    strategy: "manual"
    caption: "문서 조사에서 네 모델의 누적 입력 토큰 수와 정답률"
    curated: true
  - id: fig11
    label: "Figure 11"
    kind: "figure"
    file: "assets/devoto-2026-letting-models-manage-their-own/fig11.png"
    raw: "raw/papers/devoto-2026-letting-models-manage-their-own-figures/fig11.png"
    page: 11
    bbox_norm: [0.0819,0.12,0.9201,0.5772]
    strategy: "manual"
    caption: "기계학습 경진대회에서 네 모델이 쓴 토큰 수와 순위 백분위"
    curated: true
  - id: fig12
    label: "Figure 12"
    kind: "figure"
    file: "assets/devoto-2026-letting-models-manage-their-own/fig12.png"
    raw: "raw/papers/devoto-2026-letting-models-manage-their-own-figures/fig12.png"
    page: 11
    bbox_norm: [0.0819,0.6949,0.9201,0.8445]
    strategy: "manual"
    caption: "중간 기록을 요약할 때 기존 캐시를 쓸 수 있는 구간"
    curated: true
  - id: fig13
    label: "Figure 13"
    kind: "figure"
    file: "assets/devoto-2026-letting-models-manage-their-own/fig13.png"
    raw: "raw/papers/devoto-2026-letting-models-manage-their-own-figures/fig13.png"
    page: 12
    bbox_norm: [0.0819,0.0855,0.9201,0.3859]
    strategy: "manual"
    caption: "편집 뒤쪽의 캐시를 재사용했을 때 과제별 입력 처리량과 점수 변화"
    curated: true
---

## 요약

Devoto 등은 에이전트의 작업 기록을 요약할 시점과 범위를 모델이 직접 정할 때 과제 성적과 입력 토큰 사용량이 어떻게 달라지는지 평가했다. NVIDIA의 에이전트 실행 환경인 NOOA에서 네 모델을 대상으로 문서 조사와 기계학습 경진대회를 수행했다. 비교 조건에서는 실행 환경이 요약 시점과 범위를 정했으며, 두 조건 모두 모델이 요약문을 작성했다.

문서 조사에서 요청당 입력을 32K 토큰으로 제한했을 때 GPT-6.1 Sol의 정답률은 21%에서 56%로 상승했다. 같은 조건에서 Kimi K3는 누적 입력 토큰을 41% 줄였고 정답률은 41%에서 43%로 상승했다. 기계학습 경진대회에서는 두 관리 방식의 점수 차이가 작았다. 별도의 추론 엔진 실험에서는 기록 편집 후 캐시 일부를 재사용해 요청당 새로 처리하는 입력 토큰을 최대 15.1% 줄였다.

## 배경

문서 조사 에이전트의 작업 기록에는 최초 질문부터 문서 검색 결과와 재정 통계표까지 순서대로 쌓인다. 예를 들어 여러 회계연도의 지출액을 비교하는 과제에서는 첫 문서에서 확인한 금액과 해당 연도의 대응 관계를 최종 답변까지 보존해야 한다. 오래된 기록부터 일괄 요약하면 이후 단계에 필요한 근거도 요약 대상에 포함될 수 있다.

### 선행 연구와 연구 범위

Recursive Language Models는 긴 입력을 외부 프로그램 환경에 보관하고 모델이 필요한 부분을 찾아 처리하도록 한다. Context Language Models는 현재 컨텍스트를 편집 가능한 파일로 제공하고, SelfCompact는 모델이 요약을 시작할 시점을 판단하는 기준을 프롬프트에 명시한다. Devoto 등은 동일한 편집 도구를 여러 모델에 제공하고 입력 한도를 바꿔 각 모델의 요약 시점과 범위를 비교했다.

기록 편집은 추론 엔진이 이전 계산을 재사용할 수 있는 범위에도 영향을 준다. SideQuest는 보조 추론 과제를 통해 캐시에서 제거할 내용을 선택한다. Cache Engineering for Agents는 남은 컨텍스트의 재계산을 줄이도록 캐시 연산과 추론 엔진을 함께 설계한다. Devoto 등은 에이전트가 기록 중간을 요약한 뒤 그 뒷부분에 남은 텍스트에 대해 기존 계산을 재사용할 때의 효과를 측정했다(원문 7절, 9절).

## 핵심 개념

컨텍스트는 모델이 한 요청에서 읽는 입력 전체다. context window는 모델이 한 번에 받아들일 수 있는 토큰 수의 한도다. 논문에서 compaction은 작업 기록의 일부를 요약문으로 교체해 다음 요청의 입력 길이를 줄이는 연산을 뜻한다. NOOA는 요약 전의 기록을 별도로 보관하므로 모델은 이후에도 원본을 태그로 조회할 수 있다.

harness는 모델에 도구를 제공하고 실행 결과를 기록해 다음 요청을 구성하는 환경이다. 이 연구에서 harness 주도 관리와 모델 주도 관리를 구분하는 기준은 요약 시점과 대상 구간을 결정하는 주체다.

누적 입력 토큰 수는 작업을 수행하는 동안 보낸 모든 요청의 입력 길이를 더한 값이다. 같은 재정 통계표를 다섯 번 입력하면 표의 토큰도 다섯 번 센다. 반면 요청당 prefill 토큰 수는 출력을 생성하기 전에 엔진이 새로 처리한 입력의 양을 나타낸다. 엔진은 이전에 계산한 키와 값을 KV cache에 보관해 다음 요청에서 재사용할 수 있다.

## 방법

### 컨텍스트 관리 방식과 비교 조건

연구진은 NOOA에서 다음 두 조건을 비교했다. 그림 1은 동일한 기록 열두 개를 대상으로 각 방식이 어떤 구간을 요약하는지 보여 준다.

| 결정 | harness가 관리할 때 | 모델이 관리할 때 |
|---|---|---|
| 요약할 시점 | 입력 사용률이 80%에 이르면 요약을 요청한다. | 사용률을 보고 모델이 결정한다. 기본 지시는 85%에 이른 뒤부터 요약을 고려하라는 것이다. |
| 요약할 범위 | 처음 받은 지시와 최근 기록 10개를 원문으로 남긴다. 그 사이의 오래된 기록이 요약 대상이다. | 모델이 작업 내역을 살펴보고 연속된 구간의 시작과 끝을 고른다. |
| 다음 요청의 내용 | 초기 지시, 오래된 기록의 요약, 최근 기록이 순서대로 들어간다. | 선택한 구간의 자리에 모델이 쓴 요약이 들어간다. 구간 앞뒤의 기록은 그대로 읽을 수 있다. |

그림에서 harness는 최근 기록 10개를 보존하므로 1~2번만 요약한다. 모델은 3~9번을 골라 요약하고 1~2번도 원문으로 남길 수 있다. 따라서 모델에 맡겼을 때 생기는 선택지는 오래된 근거를 보존하고 그 뒤에 이어진 긴 탐색 과정만 줄이는 것이다. 그 선택이 유리한지는 실제로 어떤 근거를 남기고 다음에 무엇을 읽는지에 달려 있다.

![[assets/devoto-2026-letting-models-manage-their-own/fig01.png]]
*Figure 1: 처음 받은 과제와 열두 개의 기록을 두 방식으로 정리한 예. 아래쪽에서는 3~9번을 하나의 요약으로 바꾼다. (Devoto 외, 2쪽)*

모델이 고른 구간은 `collapse` 연산으로 교체한다. 논문 코드 예시 2에서는 모델이 3~17번을 “저장소 구조를 확인했고 단위 테스트는 `tests/unit`에 있다”는 내용으로 줄인다. 이후 특정 파일에 관한 9번 기록이 필요하면 원래 태그로 `self.events["9"]`를 조회한다. NOOA가 원본을 별도로 보관하므로, 짧은 요약으로 작업을 이어가다가 세부 내용이 필요한 시점에 해당 기록만 다시 읽을 수 있다.

85%는 요약 도구를 강제로 실행하는 임계값이 아니다. 모델은 매 요청에서 사용량을 확인하고, 한도에 가까워지면 별도 경고를 받는다. 이때 요약할 수도 있고, 이미 근거를 충분히 모았다고 보고 최종 답을 제출할 수도 있다. 반면 요청 자체가 한도를 초과하면 NOOA가 가장 오래된 기록을 빼고 재시도한다. 세 번 실패한 실행은 오답으로 처리한다. 따라서 성적에는 요약의 품질뿐 아니라 한도에 이르기 전에 작업을 계속할 공간을 확보했는지도 반영된다.

### 평가 과제와 성능 지표

연구진은 과제는 그대로 두고 요청당 입력 한도를 8K에서 512K 토큰까지 바꿨다. 한도가 낮을수록 같은 양의 자료를 처리하는 동안 무엇을 남길지 더 자주 결정해야 한다. 이 설계에서는 모델끼리의 점수 차이보다 **같은 모델, 같은 과제, 같은 한도**에서 두 관리 방식의 결과를 비교하는 것이 중요하다. 기록을 관리할 도구를 주었을 때의 효과를 보기 위해 네 모델에 추가 학습은 하지 않았다.

| 벤치마크 | 작업 중에 쌓이는 기록 | 점수 계산 |
|---|---|---|
| OfficeQA Pro v2 | 미국 연방 정부의 수입과 지출에 관한 질문에 답하기 위해 미리 텍스트로 변환한 문서를 검색하고 읽는다. 긴 문서 하나를 열어도 입력이 크게 늘 수 있다. | 전체 90문항 중 맞힌 비율. 오류가 난 문항도 분모에 포함한다. |
| MLE-bench Lite | Kaggle 대회에서 데이터를 확인하고 코드를 수정해 예측값을 제출한다. 이미 시도한 방법과 실행 결과를 다음 실험에 활용한다. | 22개 대회의 순위 백분위를 평균한다. 제출 점수가 없는 대회는 0으로 센다. |

문서 조사에서는 근거가 담긴 표나 구절을 다음 요청에서도 이용할 수 있어야 한다. 경진대회에서는 앞서 바꾼 코드와 그 결과를 추적해야 하지만 과제의 성패는 최종 제출물의 상대 순위로 결정된다. 따라서 문서 조사의 정답률이 5%p 올랐다는 결과와 대회 순위 백분위가 5점 올랐다는 결과는 별개의 척도로 읽어야 한다.

### 기록 편집 후 캐시 재사용 실험

그림 12의 입력은 A, B, C 세 구간으로 구성된다. 모델이 B를 한 문단으로 줄이면 A의 계산은 여전히 유효하다. C의 텍스트도 그대로지만, 이전 C의 키와 값은 요약 전의 B를 앞에 둔 상태에서 계산했다. 연속해서 일치하는 앞부분까지만 재사용하는 엔진은 A 다음부터 다시 계산한다. C에 긴 재정 문서가 남아 있다면 요약문이 짧아도 긴 문서를 다시 처리해야 한다.

![[assets/devoto-2026-letting-models-manage-their-own/fig12.png]]
*Figure 12: B를 요약문으로 교체한 뒤 일반적인 엔진이 재사용하는 구간은 A다. 새 입력에서 다시 처리하는 구간은 요약문과 C다. (Devoto 외, 11쪽)*

연구진은 편집 지점 뒤에서 텍스트가 같은 C의 키와 값까지 재사용하는 방식을 SGLang에서 시험했다. 이를 *suffix KV reuse*라고 한다. 앞 문맥이 달라진 C에 예전 값을 쓰므로 전체를 새로 계산한 결과에 대한 근사다. 따라서 실험에서는 prefill 토큰이 얼마나 줄었는지와 과제 점수가 달라졌는지를 함께 측정했다.

추론 엔진 실험에는 Qwen3.6-27B를 사용했다. 요청당 입력 한도를 32K 토큰으로 고정하고 문서 조사와 경진대회에 코드 수정 과제인 DeepSWE를 추가했다. 각 관리 조건에서 편집 지점 앞부분의 캐시만 재사용할 때와 뒷부분까지 재사용할 때의 요청당 prefill 토큰 수와 과제 점수를 비교했다.

## 결과

### 입력 한도별 문서 조사 정답률

GPT-6.1 Sol은 32K 조건에서 기록을 직접 관리해 정답률을 35%p 높였다. Kimi K3도 같은 한도에서 정답률이 올랐지만 차이는 2%p였다. DeepSeek V4 Pro의 개선 폭은 GPT보다 작았고, Opus는 한도가 좁을 때 오히려 harness가 관리하는 편이 나았다. 한도가 커지면 두 방식의 점수 차이는 대체로 줄었다(원문 4절).

| 모델 | 요청당 입력 한도 | harness가 관리한 정답률 | 모델이 관리한 정답률 | 차이 |
|---|---:|---:|---:|---:|
| GPT-6.1 Sol | 32K 토큰 | 21% | 56% | +35%p |
| Kimi K3 | 32K 토큰 | 41% | 43% | +2%p |
| Kimi K3 | 64K 토큰 | 52% | 57% | +5%p |

![[assets/devoto-2026-letting-models-manage-their-own/fig03.png]]
*Figure 3: 각 점은 90문항 정답률을 반복 실험별로 구해 같은 가중치로 평균한 값이다. 막대는 반복 실험의 최솟값과 최댓값이다. (Devoto 외, 4쪽)*

### 기계학습 경진대회 평균 순위 백분위

MLE-bench Lite에서는 가장 좁은 한도에서만 기록 관리 방식에 따른 차이가 조금 나타났다. 연구진은 대회 과제에 필요한 컨텍스트가 문서 조사보다 적기 때문일 수 있다고 해석했다. 두 과제에서 같은 32K 토큰을 허용해도 한쪽에서는 긴 문서 몇 개만 읽어도 요약 여부를 결정해야 하고, 다른 쪽에서는 이전 실험 내역을 다음 단계까지 그대로 보낼 여지가 있다.

![[assets/devoto-2026-letting-models-manage-their-own/fig04.png]]
*Figure 4: 점 하나는 해당 입력 한도에서 검증한 실행들의 평균 순위 백분위다. 문서 조사에서 보인 큰 격차는 대회 결과에서 나타나지 않았다. (Devoto 외, 5쪽)*

### 모델별 요약 빈도와 원본 재조회율

모델이 요약 기능을 자주 쓴 것과 한 번의 요약으로 많은 자리를 확보한 것은 서로 다른 결과다. DeepSeek은 가장 많은 과제에서 한 번 이상 요약했다. GPT는 요약을 한 과제의 비율이 더 낮았지만 한 번 요약했을 때 다음 요청이 가장 짧아졌고, 요약한 기록을 다시 열어 본 비율도 가장 높았다.

| 모델 | 한 번 이상 요약한 과제의 비율 | 요약 전후 입력 길이의 비율(중앙값) | 요약 후 원본을 다시 조회한 호출의 비율 |
|---|---:|---:|---:|
| GPT-6.1 Sol | 42% | 3.7배 | 18.6% |
| Kimi K3 | 45% | 2.1배 | 6.9% |
| DeepSeek V4 Pro | 53% | 1.8배 | 3.5% |
| Claude Opus 5.5 | 4% | 1.5배 | 14.1% |

![[assets/devoto-2026-letting-models-manage-their-own/fig05.png]]
*Figure 5: 모델에 기록 관리를 맡긴 실행을 모든 입력 한도에 걸쳐 집계했다. 한 과제에서 여러 번 요약해도 해당 과제는 한 번 센다. (Devoto 외, 6쪽)*

입력 길이의 비율은 요약을 결정한 요청의 입력 토큰 수를 바로 다음 요청의 입력 토큰 수로 나눈 값이다. 예를 들어 2배라면 다음 요청 길이가 절반으로 줄었다는 뜻이다. 다음 요청에는 방금 실행한 도구의 출력도 들어가므로 이 값이 1배보다 작을 수도 있다. 요약하려던 구간과 요약문의 글자 수만 비교해서는 이 변화를 알 수 없다.

재조회 비율의 분모는 과제 수가 아니라 개별 요약 호출 수다. 원문 그림 6은 보관된 기록을 태그로 다시 읽은 경우를 집계한다. 같은 사실을 다른 경로로 되찾는 경우까지 세지는 않으므로 연구진은 이를 하한으로 본다. Opus의 14.1%는 특히 주의가 필요하다. 전체 과제의 4%에서만 요약했으므로 재조회 여부를 관찰한 사례 자체가 적다.

![[assets/devoto-2026-letting-models-manage-their-own/fig06.png]]
*Figure 6: 왼쪽 상자는 요약 전후 길이 비율의 가운데 50%를, 수염은 5~95백분위를 나타낸다. 오른쪽은 요약한 뒤 해당 원본을 다시 읽은 비율이다. (Devoto 외, 7쪽)*

### 입력 한도 경고에 대한 모델별 반응

연구진은 64K 조건에서 첫 경고가 들어간 요청부터 모델이 요약하거나 최종 답을 제출할 때까지의 행동을 따로 추적했다. GPT는 API 사용법을 확인하는 경우가 많았고, DeepSeek은 어떤 기록을 줄일 수 있는지 작업 내역을 먼저 살펴보는 경우가 많았다. Opus는 경고를 받은 사례의 88%에서 답을 제출했다. 경고가 작업을 계속하기 위한 정리 신호로 작용하는지, 작업을 마칠 신호로 작용하는지부터 모델마다 달랐다.

| 모델 | 첫 경고 뒤 관찰한 행동 | 첫 경고를 받은 사례 중 해당 비율 |
|---|---|---:|
| GPT-6.1 Sol | API 설명을 읽은 뒤 요약했다. | 69% |
| Kimi K3 | 곧바로 요약했다. | 49% |
| DeepSeek V4 Pro | 작업 내역을 살펴본 뒤 요약했다. | 46% |
| Claude Opus 5.5 | 최종 답을 제출했다. | 88% |

![[assets/devoto-2026-letting-models-manage-their-own/fig07.png]]
*Figure 7: 64K 한도에서 첫 경고를 받은 사례를 후속 행동별로 나눈 분포다. 경고까지 가지 않고 끝난 과제는 이 비율의 분모에 들어가지 않는다. (Devoto 외, 7쪽)*

### 사용률 기준에 따른 첫 요약 시점

기본 실험의 85% 지시는 같은 도구를 가진 모델이 언제 처음 요약하는지에도 영향을 주었다. 연구진은 이 지시를 빼고 첫 요약 시점의 사용률을 다시 측정했다. 예를 들어 128K 한도에서 Kimi의 중앙값은 약 84%에서 29%로 낮아졌다. 지시가 없으면 입력 공간의 4분의 3 가까이가 남은 시점에도 기록을 줄이기 시작한 셈이다.

| 모델과 요청당 한도 | 85% 지시가 있을 때 | 시점 지시를 뺐을 때 |
|---|---|---|
| Kimi K3, 128K 토큰 | 첫 요약 시 사용률 약 84% | 29% |
| DeepSeek V4 Pro, 256K 토큰 | 첫 요약 시 사용률 83% | 40% |
| Claude Opus 5.5, 128K 토큰 | 기본 지시 아래에서는 요약 자체가 드물었다. | 첫 요약 시 사용률 16% |

![[assets/devoto-2026-letting-models-manage-their-own/fig08.png]]
*Figure 8: 각 과제에서 첫 요약을 한 번씩 골라 그때의 사용률 중앙값을 표시했다. 점이 없는 조건에서는 해당 모델이 한 번도 요약하지 않았다. (Devoto 외, 8쪽)*

논문에서 *context anxiety*는 공간이 충분히 남아 있는데도 모델이 일찍 기록을 줄이는 행동을 가리킨다. 첫 요약 시점과 정답률은 비교 대상이 다르다. 위 표는 모델이 직접 관리하는 두 조건을 비교한다. 한편 128K 이상에서 지시를 뺀 Kimi와 DeepSeek의 문서 조사 점수가 약 8%p 낮았다는 결과는 **harness가 관리한 조건**을 기준으로 한 값이다. GPT와 Opus에서는 그에 견줄 정확도 변화가 관찰되지 않았다.

### 관리 방식별 누적 토큰 사용량

Kimi의 32K 문서 조사에서는 누적 입력이 약 6,200만 토큰에서 약 3,600만 토큰으로 줄었다. 논문이 보고한 감소율은 41%이고 정답률은 41%에서 43%로 바뀌었다. 같은 모델의 64K 조건에서도 누적 입력은 약 11% 줄고 정답률은 52%에서 57%로 올랐다. 앞서 GPT가 32K 조건에서 얻은 큰 정답률 이득에는 Kimi와 비슷한 규모의 입력 절감이 동반되지는 않았다.

![[assets/devoto-2026-letting-models-manage-their-own/fig09.png]]
*Figure 9: Kimi의 두 32K 지점을 비교하면 모델이 기록을 관리한 쪽이 왼쪽에 있고 조금 더 높다. 같은 입력 한도에서 누적 입력은 적고 정답률은 소폭 높았다. (Devoto 외, 9쪽)*

그림 10은 같은 비교를 네 모델로 넓힌다. 요청 한도는 점에 붙은 값이고 가로축은 실제 누적 입력이다. 같은 모델의 같은 한도가 표시된 점을 찾아야 기록 관리 방식을 바꿨을 때의 차이를 읽을 수 있다. 실행 기록이 95% 미만으로 확보된 경우는 이 그림에서 제외했다.

![[assets/devoto-2026-letting-models-manage-their-own/fig10.png]]
*Figure 10: 문서 조사에서 누적 입력과 정답률을 비교했다. 가로축의 순서는 실제 사용량 순서이므로 표시된 요청 한도가 작은 순서와 다를 수 있다. (Devoto 외, 10쪽)*

경진대회의 그림 11은 가로축에 입력과 **출력** 토큰을 모두 더한다. 같은 프롬프트를 여러 번 보내면 매번 포함하며, 선은 허용한 입력 한도가 증가하는 순서로 잇는다. 더 큰 한도를 허용했더라도 실제로 쓴 총량이 줄면 선이 왼쪽으로 향한다. Kimi의 경우 여러 한도에서 얻은 값을 같은 가중치로 평균한 점도 있다.

![[assets/devoto-2026-letting-models-manage-their-own/fig11.png]]
*Figure 11: 대회별 평균 순위 백분위와 입력 및 출력 토큰의 합을 비교했다. 문서 조사의 그림 10과는 토큰 집계 범위가 다르다. (Devoto 외, 11쪽)*

### 캐시 재사용에 따른 요청당 재계산 토큰 수

| 과제 | 모델이 관리할 때 요청당 prefill 토큰 감소율 | harness가 관리할 때 요청당 prefill 토큰 감소율 |
|---|---:|---:|
| OfficeQA Pro | 15.1% | 12.6% |
| MLE-bench Lite | 5.6% | 5.3% |
| DeepSWE | 4.3% | 1.0% |

문서 조사에서는 편집 지점 뒤에 그대로 남은 텍스트가 평균 약 1만 토큰으로, 입력의 약 60%였다. 도구로 읽은 긴 문서가 이 구간에 남아 있어 계산을 재사용할 여지가 컸다. 경진대회에서도 두 관리 방식 모두에서 prefill 토큰이 줄었지만 감소율은 약 5%였다. 같은 최적화를 적용해도 편집 뒤에 남은 기록의 길이에 따라 효과가 달라진다.

![[assets/devoto-2026-letting-models-manage-their-own/fig13.png]]
*Figure 13: 왼쪽은 요청당 새로 처리한 입력의 감소율이고, 오른쪽은 각 과제의 고유 지표로 측정한 점수 변화다. (Devoto 외, 12쪽)*

연구진은 이 실험에서 뒤쪽 캐시 재사용에 따른 성능 저하를 측정할 수 없었다고 보고했다. Kimi의 누적 입력 41% 감소와 Qwen의 요청당 prefill 토큰 15.1% 감소는 모델도 분모도 다르다. 전자는 기록을 고르는 방식을 바꿨을 때 작업 전체에 보낸 텍스트의 변화이고, 후자는 엔진이 캐시를 처리하는 방식을 바꿨을 때 요청 한 건에서 다시 계산한 입력의 변화다.

## 한계

이 연구는 컨텍스트 관리 능력을 세 가지 결정으로 나누어 관찰했다. 모델은 남은 공간을 보고 요약할 때를 정하고, 작업 기록에서 줄일 구간을 선택하며, 뒤에 필요해진 세부 사항은 보관된 원본에서 다시 읽는다. 그림 5~8은 각각의 결정이 실행 기록에 어떻게 나타나는지 보여 준다. 다만 GPT가 큰 폭으로 요약하고 원본도 자주 조회했다는 관찰만으로, 두 행동 중 어느 쪽이 35%p의 정답률 상승에 얼마나 기여했는지 분리하기는 어렵다.

- **점수의 불확실성.** 문서 조사 90문항과 경진대회 22개로는 작은 차이가 반복될지 판단하기 어렵다. Kimi의 32K 결과에서는 2%p의 정답률 차이와 41%의 누적 입력 차이를 각각 해석해야 한다.
- **장기 과제의 재현 범위.** 입력 한도를 낮추면 같은 과제에서 기록을 줄일 일이 많아진다. 실제로 오랜 시간이 걸리는 과제에서 목표나 필요한 정보가 달라지는 과정까지 재현하지는 못한다. 한도 초과 시 오래된 기록을 제거하는 규칙도 점수에 영향을 줄 수 있다.
- **모델별 차이의 원인.** 평가 대상 모델이 어떤 방식으로 기록 관리를 학습했는지 연구진은 알지 못한다. GPT가 비슷한 편집 작업을 학습해 좋은 성적을 얻었을 가능성은 저자들의 가설이다.
- **서비스 비용으로의 환산.** 캐시 실험은 한 엔진과 한 모델에서 수행했다. 요청당 prefill 토큰 감소율을 사용자가 답을 받기까지 걸린 시간이나 전체 요금의 감소율로 바꾸려면 별도의 측정이 필요하다.

### 후속 연구 과제

저자들은 모델 학습과 엔진 설계에 관한 두 가지 후속 과제를 제시했다. 모델에는 작업 중 어느 시점에 어떤 근거를 남기고 요약할지 학습시킬 수 있다. 엔진에는 harness가 어떤 구간을 편집했는지 전달해, 필요 없어진 캐시는 해제하고 재사용할 수 있는 계산은 보존하도록 설계할 수 있다(원문 10절).

## 핵심 용어

| 용어 | 이 논문에서의 의미 |
|---|---|
| NOOA | 모델이 현재 작업 기록을 살피고 일부를 요약하거나 보관된 원본을 조회할 수 있는 NVIDIA의 에이전트 harness |
| collapse | 시작과 끝을 지정한 연속 기록을 요약문으로 교체하는 연산. 원본은 태그로 조회할 수 있다. |
| context anxiety | 입력 공간이 충분히 남은 상태에서 모델이 일찍 요약을 시작하는 현상. 실험에서는 첫 요약 시점의 입력 사용률로 살펴봤다. |
| suffix KV reuse | 기록 중간을 편집한 뒤 텍스트가 그대로인 뒷부분의 키와 값을 재사용해 prefill을 줄이는 방법 |

## 관련 페이지

- 모델이 다음 단계에서 읽을 근거를 고르는 원칙과 장기 작업의 요약 방식을 다룬다. [[agents/anthropic-2025-effective-context-engineering-for-ai|에이전트의 컨텍스트 설계]]
- 긴 원문을 외부 환경에 보관하고 모델이 필요한 부분을 골라 읽는 접근을 설명한다. Devoto 등이 관련 연구로 비교한 방법이다. [[agents/zhang-2026-recursive-language-models|Recursive Language Models]]
- 도구 출력을 압축할 때 입력 절감량을 어떤 기준으로 측정하는지 비교한다. [[overviews/headroom-context-compression-overview|Headroom 컨텍스트 압축 자료 지도]]
