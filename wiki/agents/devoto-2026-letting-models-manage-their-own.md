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

재정 문서 수십 곳을 뒤져 금액 하나를 찾아야 한다고 하자. 에이전트가 문서를 열 때마다 읽은 내용이 작업 기록에 쌓인다. 다음 문서를 읽을 자리를 만들려면 지난 기록을 줄여야 하는데, 방금 찾아낸 금액도 그때 함께 사라질 수 있다. NVIDIA 연구진은 작업 중인 모델에게 어떤 기록을 언제 요약할지 직접 고르게 했다.

효과는 문서를 많이 읽어야 하고 한 번에 읽을 수 있는 양은 적을 때 가장 뚜렷했다. 미국 연방 재정 문서에서 답을 찾는 실험에서 요청 한도를 32K 토큰으로 정하자, GPT-6.1 Sol의 정답률은 실행 환경이 정리를 맡았을 때 21%에서 모델이 맡았을 때 56%로 올랐다. 같은 도구를 받은 Claude Opus 5.5는 기록을 거의 정리하지 않았다. 기계학습 경진대회에서는 두 방식의 점수 차이도 작았다.

## 무엇을 남길지 정하는 두 가지 방법

에이전트가 다음 답을 쓸 때 읽는 입력에는 처음 받은 과제와 지금까지의 대화, 도구로 조회한 결과가 함께 들어간다. 이렇게 한 번에 읽을 수 있는 토큰 수에는 한도가 있다. 여러 차례 자료를 읽는 동안 그 한도에 가까워지면, 긴 기록 일부를 짧은 요약으로 바꿔 자리를 확보할 수 있다. 이 작업을 compaction이라고 한다.

연구진은 NVIDIA의 에이전트 실행 환경인 NOOA에서 두 방식을 비교했다. 둘 다 모델이 요약문을 쓴다. 달라지는 것은 **누가 요약할 시점과 구간을 고르는가**다. 도구와 작업 기록을 관리하는 실행 환경을 논문에서는 harness라고 부른다.

| 결정 | 실행 환경이 관리할 때 | 모델이 직접 관리할 때 |
|---|---|---|
| 언제 정리하나 | 입력 한도의 80%에 이르면 실행 환경이 요약을 요청한다. | 모델은 현재 사용량을 보고 정한다. 기본 실험에서는 85%에 이른 뒤부터 요약을 고려하라는 지시를 받는다. |
| 어느 부분을 줄이나 | 처음 받은 지시와 최근 기록 10개를 남기고 그 사이의 오래된 기록을 요약한다. | 모델이 연속된 구간을 고르고 그 자리에 들어갈 요약을 작성한다. |
| 한도에 가까워지면 어떻게 되나 | 정해진 규칙에 따라 요약을 시작한다. | 모델은 한도가 가깝다는 경고를 받는다. 요약하거나 작업을 마치고 답을 낼 수 있다. |

논문 그림 1의 예에서는 기록이 1번부터 12번까지 있다. 실행 환경은 처음 받은 과제와 최근 기록 10개를 남겨야 하므로 1~2번을 요약한다. 모델은 같은 기록에서 3~9번을 골라 요약할 수 있다. 나중에 7번 기록의 정확한 문구가 필요해지면 태그로 원본을 다시 읽을 수도 있다. 모델이 요약한 뒤에도 NOOA가 원래 기록을 따로 보관하기 때문이다.

![[assets/devoto-2026-letting-models-manage-their-own/fig01.png]]
*Figure 1: 실행 환경은 최근 기록 10개를 남긴다. 모델은 3~9번을 직접 골라 요약하고 원본을 따로 보관한다. (Devoto 외, 2쪽)*

이 기능이 유용하려면 모델이 요약할 때와 원본을 다시 펼칠 때를 모두 판단해야 한다. 아직 쓸 자료를 너무 일찍 요약하면 다음 단계에서 다시 읽어야 한다. 반대로 기록이 한도를 넘도록 정리를 미루면, 실험 환경은 가장 오래된 기록부터 빼고 요청을 다시 보낸다. 세 번 실패한 실행은 오답으로 처리한다. 한도를 넘긴 뒤의 처리까지 두 방식의 최종 점수에 반영된다.

## 문서 조사와 기계학습 경진대회

문서 조사 과제에서는 다음 문서를 열 때마다 입력이 빠르게 길어진다. OfficeQA Pro v2에는 미국 연방 정부의 수입과 지출을 묻는 질문 90개가 있다. 에이전트는 미리 텍스트로 변환해 둔 문서에서 자료를 찾아 답한다. 연구진은 오류가 난 실행까지 포함해 90문제 중 몇 문제를 맞혔는지 계산했다. 그림 3의 점은 반복 실험 점수의 평균이고 막대는 그중 최솟값과 최댓값이다.

MLE-bench Lite에서는 Kaggle 대회 22개에 참가해 데이터를 살펴보고 코드를 작성한 뒤 예측값을 제출한다. 여기서는 앞선 실험에서 어떤 코드를 바꿨고 결과가 어땠는지 기억해야 한다. 성적은 대회별 순위 백분위로 환산한 뒤 22개 대회의 평균을 낸다. 점수를 받지 못한 대회는 0으로 센다. 따라서 이 과제의 1점과 문서 조사 정답률의 1%p는 뜻이 다르다.

연구진은 한 번의 요청에 허용하는 입력을 8K에서 512K 토큰까지 바꿨다. 같은 문서를 읽어도 한도가 작으면 다음 자료를 열기 전에 무엇을 남길지 더 자주 결정해야 한다. 이 방법을 쓰면 같은 문제를 풀면서 입력 공간이 넉넉할 때와 부족할 때를 비교할 수 있다.

## 성적이 달라진 조건

문서 조사에서는 GPT-6.1 Sol이 기록을 직접 고를 때 얻은 이득이 컸다. 32K에서 정답률은 35%p 올랐다. Kimi K3는 같은 한도에서 정답률 차이가 2%p였지만, 문제를 풀며 반복해서 읽은 입력의 총량이 크게 줄었다. 원문 그림 3과 9, 7절에서 조건이 같은 값끼리 비교하면 다음과 같다.

| 모델과 요청당 한도 | 실행 환경이 관리한 정답률 | 모델이 관리한 정답률 | 모델이 직접 관리했을 때의 누적 입력 |
|---|---:|---:|---|
| GPT-6.1 Sol, 32K | 21% | 56% | Kimi에서 관찰한 만큼의 절감 효과는 보고되지 않았다. |
| Kimi K3, 32K | 41% | 43% | 약 6,200만 토큰에서 약 3,600만 토큰으로 줄었다. 논문이 보고한 감소율은 41%다. |
| Kimi K3, 64K | 52% | 57% | 약 11% 줄었다. |

![[assets/devoto-2026-letting-models-manage-their-own/fig03.png]]
*Figure 3: 문서 조사에서는 입력 한도가 32K일 때 GPT의 두 곡선이 크게 벌어진다. 같은 한도에서 정답률은 21%와 56%다. (Devoto 외, 4쪽)*

32K와 3,600만 토큰은 서로 다른 양이다. 32K는 한 요청에서 읽을 수 있는 최대 길이다. 반면 논문 그림 9의 누적 입력은 실행 중 매번 보낸 입력을 더한 값이다. 같은 문단을 다음 요청에도 보내면 다시 센다. 엔진이 그 문단의 계산 결과를 이미 저장해 두었더라도 이 합계에는 들어간다. 그래서 한도가 같아도 누적 입력은 크게 달라질 수 있다.

![[assets/devoto-2026-letting-models-manage-their-own/fig09.png]]
*Figure 9: 32K에서 Kimi가 기록을 관리하자 누적 입력은 41% 줄었고 정답률은 41%에서 43%로 바뀌었다. (Devoto 외, 9쪽)*

입력 한도가 커질수록 문서 조사에서 두 관리 방식의 점수 차이는 대체로 줄었다. DeepSeek V4 Pro는 모델이 기록을 맡았을 때 얻은 이득이 GPT보다 작았고, Opus는 좁은 한도에서 실행 환경이 맡았을 때 성적이 더 좋았다. 대회 과제에서는 가장 좁은 한도에서만 작은 차이가 나타났다. 연구진은 이 과제들이 문서 조사보다 적은 컨텍스트로 풀리기 때문일 수 있다고 해석했다(4절, 그림 3~4).

![[assets/devoto-2026-letting-models-manage-their-own/fig04.png]]
*Figure 4: 경진대회에서는 입력 한도가 커질수록 두 방식의 평균 순위 백분위가 대체로 비슷해진다. (Devoto 외, 5쪽)*

## 모델마다 달랐던 기록 정리 습관

### 요약한 횟수와 남긴 분량

가장 많은 과제에서 요약을 시도한 모델은 DeepSeek이었다. 한 번 요약할 때 입력을 가장 많이 줄인 모델은 GPT였다. 두 수치를 구별해야 하는 이유는, 모델이 요약 기능을 자주 썼다는 사실만으로는 다음 요청에 얼마나 많은 자리를 확보했는지 알 수 없기 때문이다.

![[assets/devoto-2026-letting-models-manage-their-own/fig05.png]]
*Figure 5: 기록을 한 번이라도 요약한 과제의 비율은 DeepSeek이 53%로 가장 높고 Opus가 4%로 가장 낮다. (Devoto 외, 6쪽)*

| 모델 | 한 번이라도 요약한 과제의 비율 | 요약 직전 입력 길이를 다음 요청 길이로 나눈 값 | 요약한 뒤 원본을 다시 조회한 비율 |
|---|---:|---:|---:|
| DeepSeek V4 Pro | 53% | 1.8배 | 3% |
| Kimi K3 | 45% | 2.1배 | 7% |
| GPT-6.1 Sol | 42% | 3.7배 | 19% |
| Claude Opus 5.5 | 4% | 1.5배 | 14% |

가운데 열은 모든 입력 한도에서 관찰한 요약 호출의 중앙값이다. 2배라면 다음 요청이 직전 요청의 절반 길이였다는 뜻이다. 다음 요청에는 요약을 실행한 결과도 들어가므로, 이 값은 요약문 자체의 길이만 잰 수치와 다르다. 마지막 열은 요약 후 원본을 명시적으로 불러온 호출만 센 값이다. 특히 Opus는 요약 횟수가 적어 14%라는 추정치의 불확실성이 크다(그림 5~6).

![[assets/devoto-2026-letting-models-manage-their-own/fig06.png]]
*Figure 6: 왼쪽은 요약 전후 입력 길이의 비율, 오른쪽은 모델이 요약한 기록을 다시 열어 본 비율이다. (Devoto 외, 7쪽)*

### 입력이 거의 찼다는 경고에 보인 반응

64K 조건에서 연구진은 첫 경고부터 모델이 요약하거나 최종 답을 낼 때까지 지켜봤다. GPT는 경고를 받은 사례의 69%에서 API 사용 설명을 읽고 요약했다. DeepSeek은 46%에서 작업 기록부터 살펴본 뒤 요약했고, Kimi는 49%에서 곧바로 요약했다. Opus는 대개 경고를 받은 뒤 답을 제출하고 작업을 마쳤다(그림 7).

![[assets/devoto-2026-letting-models-manage-their-own/fig07.png]]
*Figure 7: 첫 경고 뒤 GPT는 주로 API 설명을 읽었고, Opus는 대부분 답을 제출했다. (Devoto 외, 7쪽)*

여기서 69%의 분모는 64K에서 첫 경고를 받은 사례다. 앞 표에서 GPT가 요약한 과제가 42%였다는 수치는 여러 입력 한도를 합친 전체 과제를 분모로 삼는다. 서로 다른 상황을 센 값이므로 두 비율은 함께 성립한다.

### 아직 자리가 남았을 때의 요약

연구진은 기본 지시에서 ‘입력을 85% 쓴 뒤부터 요약을 고려하라’는 조건을 빼고 다시 실험했다. Kimi는 한도가 128K일 때 지시가 있으면 공간을 약 84% 쓴 시점에 처음 요약했다. 지시를 빼자 중앙값이 29%로 내려갔다. DeepSeek도 256K에서 83%에서 40%로 내려갔다. 기본 지시 아래서는 거의 요약하지 않았던 Opus도 지시를 빼자 128K에서 사용률 16%에 첫 요약을 했다(그림 8).

![[assets/devoto-2026-letting-models-manage-their-own/fig08.png]]
*Figure 8: 요약 시점을 지시한 경우와 모델에 맡긴 경우를 비교했다. 점이 낮을수록 공간이 많이 남았을 때 처음 요약했다. (Devoto 외, 8쪽)*

논문은 여유 공간이 많은데도 모델이 일찍 요약하는 현상을 context anxiety라고 부른다. 실제로 측정한 것은 첫 요약을 했을 때 사용 중이던 공간의 비율이다. 128K 이상에서 시점 지시를 뺀 Kimi와 DeepSeek의 문서 조사 점수는 실행 환경이 정리했을 때보다 약 8%p 낮았다. GPT와 Opus에서는 그만한 정확도 변화가 관찰되지 않았다. 한도를 아끼려고 일찍 정리하는 선택이 과제 성적에도 도움이 되는지는 모델별로 확인해야 한다.

### 과제별 토큰 사용량

![[assets/devoto-2026-letting-models-manage-their-own/fig10.png]]
*Figure 10: 문서 조사 결과다. 가로축은 매 요청에서 읽은 입력을 모두 더한 값이다. 같은 한도에서 점이 왼쪽에 있을수록 적게 읽었다. (Devoto 외, 10쪽)*

![[assets/devoto-2026-letting-models-manage-their-own/fig11.png]]
*Figure 11: 경진대회 결과다. 가로축에는 입력과 출력 토큰을 모두 더했고, 세로축에는 평균 순위 백분위를 표시했다. (Devoto 외, 11쪽)*

## 짧아진 입력을 처리하는 비용

기록이 짧아져도 추론 엔진이 새로 계산해야 하는 양은 늘 수 있다. 보통 엔진은 이전 요청과 앞부분이 일치하면 그 구간에서 이미 구한 값을 다시 쓴다. 모델이 이전 토큰을 참조할 때 쓰는 값을 저장해 둔 것이 KV cache다.

원문 그림 12처럼 기록이 A, B, C 순서로 들어 있고 모델이 가운데 B를 짧게 요약했다고 하자. A까지는 앞선 요청과 같으므로 기존 계산을 쓸 수 있다. C는 글자 하나 바뀌지 않았지만 그 앞에 있던 B가 달라졌다. 앞에서부터 일치하는 구간만 찾는 엔진은 C까지 새로 계산한다. C가 긴 문서라면 B를 줄여 얻은 이득의 일부를 여기서 잃는다.

![[assets/devoto-2026-letting-models-manage-their-own/fig12.png]]
*Figure 12: 가운데 B를 요약하면 A의 계산값은 그대로 쓸 수 있다. 앞부분만 비교하는 엔진은 요약문 뒤의 C를 다시 처리한다. (Devoto 외, 11쪽)*

연구진은 SGLang에서 C에 저장해 둔 값까지 다시 쓰는 방식을 시험했다. 이를 suffix KV reuse라고 한다. C의 앞 문맥이 달라졌으므로 이전 값을 쓰는 것은 처음부터 다시 계산한 결과에 대한 근사다. 계산량이 줄어드는지와 답의 품질이 달라지는지를 함께 측정한 이유다.

이 실험은 Qwen3.6-27B 한 모델에서 요청 한도를 32K로 고정했다. 모델이 기록을 관리한 조건에서, 기존 방식보다 요청당 새로 처리한 입력 토큰이 OfficeQA Pro에서는 15.1%, MLE-bench Lite에서는 5.6%, DeepSWE에서는 4.3% 줄었다. 이때 입력을 읽고 첫 출력을 준비하는 계산 단계를 prefill이라고 한다. 문서 조사에서는 편집 위치 뒤에 그대로 남은 부분이 평균 약 1만 토큰으로 입력의 약 60%를 차지해, 다시 쓸 수 있는 양도 컸다(7절, 그림 13).

![[assets/devoto-2026-letting-models-manage-their-own/fig13.png]]
*Figure 13: 왼쪽은 캐시를 재사용해 줄인 입력 처리량, 오른쪽은 과제 점수의 변화다. 입력 처리량은 문서 조사에서 가장 많이 줄었다. (Devoto 외, 12쪽)*

연구진은 세 과제의 성적에서 측정할 만한 차이를 발견하지 못했다. 여기서 최대 15% 줄었다는 양은 요청당 prefill에서 새로 처리한 입력이다. 사용자가 답을 받기까지 걸린 시간과 전체 실행 요금은 이 실험으로 알 수 없다.

## 결과를 해석할 때의 한계

- **표본 규모.** 문서 조사는 90문항, 기계학습 경진대회는 22개였다. 특히 Kimi의 정답률 41%와 43%처럼 작은 차이가 반복 실험에서도 유지될지는 이 결과만으로 판단하기 어렵다.
- **실제 장기 과제와의 차이.** 연구진은 같은 과제에서 입력 한도를 줄여 기록 정리가 자주 필요하도록 했다. 며칠에 걸쳐 목표와 자료가 바뀌는 작업까지 재현한 것은 아니다. 한도를 넘겼을 때 오래된 기록을 제거하는 규칙도 점수에 영향을 줄 수 있다.
- **학습 과정.** 네 모델에 같은 API를 줬지만 모델들이 어떻게 학습됐는지는 알 수 없다. GPT가 기록 정리와 비슷한 작업을 학습했을 가능성은 저자들의 가설이다.
- **추론 엔진.** 캐시 재사용 결과는 SGLang 한 엔진과 Qwen 한 모델에서 얻었다. 다른 엔진에서 같은 만큼 계산이 줄어드는지, 사용자가 느끼는 응답 속도가 빨라지는지는 별도로 측정해야 한다.

## 핵심 용어

| 용어 | 뜻 |
|---|---|
| NOOA | 모델이 작업 기록을 읽고 요약하거나 원본을 다시 조회할 수 있는 NVIDIA의 에이전트 실행 환경 |
| collapse | 모델이 고른 연속된 기록을 요약문으로 바꾸고 원본을 보관하는 연산 |
| context anxiety | 입력 공간이 충분히 남았을 때도 모델이 일찍 요약하는 현상 |
| suffix KV reuse | 기록 중간을 편집한 뒤, 그 뒤에 남은 글에 대해 이전에 계산한 값을 재사용하는 방법 |

## 관련 페이지

- [[agents/anthropic-2025-effective-context-engineering-for-ai|에이전트의 컨텍스트 설계]]에서는 긴 작업에서 어떤 정보를 남길지 결정하는 여러 방법을 다룬다.
- [[overviews/headroom-context-compression-overview|Headroom 컨텍스트 압축 자료 지도]]에서는 도구가 입력을 줄였을 때 절감률을 어떻게 측정했는지 비교할 수 있다.
