---
title: "Training Language Models to Orchestrate Their Own Exploration"
type: paper
year: 2026
category: agents
raw_path: /Users/kmyu/Desktop/project/ai-wiki/raw/papers/wu-2026-training-language-models-to-orchestrate.pdf
raw_filename: "wu-2026-training-language-models-to-orchestrate.pdf"
source_collection: external
authors: "Ian Wu, Yuxiao Qu, Amrith Setlur, Shilun Li, Xuandi Ren, Satyaki Chakraborty, Venkatesan Guruswami, Aviral Kumar"
arxiv_id: "2612.13552v1"
url: "https://arxiv.org/pdf/2612.13552v1"
tags: [agents, multi-agent, orchestration, inference-time-scaling, reinforcement-learning, mathematical-reasoning, lore]
figures:
  - id: fig01
    label: Figure 1
    kind: figure
    file: assets/wu-2026-training-language-models-to-orchestrate/fig01.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/fig01.png
    caption: "단일 추론과 LOrE의 탐색 범위 및 생성 토큰 수에 따른 세 벤치마크 평균 점수 차이"
    page: 1
    bbox_norm: [0.0915, 0.2513, 0.9085, 0.447]
    strategy: manual
    curated: false
  - id: fig02
    label: Figure 2
    kind: figure
    file: assets/wu-2026-training-language-models-to-orchestrate/fig02.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/fig02.png
    caption: "TCSBench 오답에서 추론 구간별로 새 방향에 쓴 비율과 앞부분을 가렸을 때의 엔트로피 변화"
    page: 5
    bbox_norm: [0.1133, 0.1077, 0.8782, 0.2728]
    strategy: caption-region
    curated: false
  - id: fig03
    label: Figure 3
    kind: figure
    file: assets/wu-2026-training-language-models-to-orchestrate/fig03.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/fig03.png
    caption: "단일 추론과 RC, RSA에서 추론이 길어질 때 새 방향의 비중이 줄어드는 양상"
    page: 6
    bbox_norm: [0.6494, 0.4202, 0.9079, 0.6323]
    strategy: caption-region
    curated: false
  - id: fig04
    label: Figure 4
    kind: figure
    file: assets/wu-2026-training-language-models-to-orchestrate/fig04.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/fig04.png
    caption: "조율 모델이 방향을 제안하고 병렬 실행 결과를 모아 다음 탐색이나 최종 답변을 결정하는 과정"
    page: 7
    bbox_norm: [0.451, 0.1679, 0.9085, 0.3258]
    strategy: manual
    curated: true
  - id: fig05
    label: Figure 5
    kind: figure
    file: assets/wu-2026-training-language-models-to-orchestrate/fig05.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/fig05.png
    caption: "후보를 제안한 추론은 버리고 선택 근거를 다시 작성하는 합성 학습 데이터 생성 절차"
    page: 10
    bbox_norm: [0.5851, 0.2035, 0.8911, 0.391]
    strategy: caption-region
    curated: false
  - id: fig06
    label: Figure 6
    kind: figure
    file: assets/wu-2026-training-language-models-to-orchestrate/fig06.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/fig06.png
    caption: "TCSBench에서 9B 모델의 학습 단계별 턴당 평균 새 방향 수"
    page: 11
    bbox_norm: [0.606, 0.0998, 0.9026, 0.3224]
    strategy: caption-region
    curated: false
  - id: fig07
    label: Figure 7
    kind: figure
    file: assets/wu-2026-training-language-models-to-orchestrate/fig07.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/fig07.png
    caption: "9B와 27B 모델의 학습 단계별 평균 생성 토큰 수와 세 벤치마크 점수"
    page: 13
    bbox_norm: [0.0921, 0.0926, 0.9079, 0.337]
    strategy: caption-region
    curated: true
  - id: fig08
    label: Figure 8
    kind: figure
    file: assets/wu-2026-training-language-models-to-orchestrate/fig08.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/fig08.png
    caption: "9B 모델의 학습 단계에 따른 조율 오류 비율과 턴당 방향 수 및 탐색 턴 수"
    page: 14
    bbox_norm: [0.0921, 0.0998, 0.5257, 0.3316]
    strategy: caption-region
    curated: false
  - id: fig09
    label: Figure 9
    kind: figure
    file: assets/wu-2026-training-language-models-to-orchestrate/fig09.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/fig09.png
    caption: "조율과 실행, 답안 작성 중 한 역할의 학습을 생략했을 때의 점수 하락 폭"
    page: 17
    bbox_norm: [0.0921, 0.0998, 0.5217, 0.2834]
    strategy: caption-region
    curated: false
  - id: fig10
    label: Figure 10
    kind: figure
    file: assets/wu-2026-training-language-models-to-orchestrate/fig10.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/fig10.png
    caption: "턴당 실행 방향 수를 1개, 3개, 5개로 제한하고 탐색 길이를 조절한 결과"
    page: 19
    bbox_norm: [0.0921, 0.0998, 0.9079, 0.2418]
    strategy: caption-region
    curated: false
  - id: fig11
    label: Figure 11
    kind: figure
    file: assets/wu-2026-training-language-models-to-orchestrate/fig11.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/fig11.png
    caption: "성공한 탐색에서 기준 턴 이후 핵심 방향이 나타난 비율과 그중 새 방향의 비중"
    page: 20
    bbox_norm: [0.6335, 0.1044, 0.9079, 0.2224]
    strategy: caption-region
    curated: false
  - id: fig12
    label: Figure 12
    kind: figure
    file: assets/wu-2026-training-language-models-to-orchestrate/fig12.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/fig12.png
    caption: "ArxivMath에서 독립적으로 반복한 전체 실행 수에 따른 한 번 이상 정답을 얻을 확률"
    page: 21
    bbox_norm: [0.6654, 0.4785, 0.9079, 0.6763]
    strategy: caption-region
    curated: false
  - id: fig13
    label: Figure 13
    kind: figure
    file: assets/wu-2026-training-language-models-to-orchestrate/fig13.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/fig13.png
    caption: "27B 모델이 ArxivMath에서 잘못된 접근을 포기하는 비율과 이후 새 접근을 선택한 비율"
    page: 21
    bbox_norm: [0.0921, 0.0998, 0.9079, 0.2539]
    strategy: caption-region
    curated: true
  - id: fig14
    label: Figure 14
    kind: figure
    file: assets/wu-2026-training-language-models-to-orchestrate/fig14.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/fig14.png
    caption: "잘못된 접근을 알려 주는 힌트 유무와 재개 시점에 따른 포기율"
    page: 22
    bbox_norm: [0.5705, 0.2655, 0.9022, 0.46]
    strategy: caption-region
    curated: false
  - id: fig15
    label: Figure 15
    kind: figure
    file: assets/wu-2026-training-language-models-to-orchestrate/fig15.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/fig15.png
    caption: "합성 데이터 생성 과정에서 제안한 후보 수와 선별 후 실행에 넘긴 방향 수"
    page: 36
    bbox_norm: [0.0921, 0.0998, 0.9079, 0.5495]
    strategy: caption-region
    curated: false
  - id: fig16
    label: Figure 16
    kind: figure
    file: assets/wu-2026-training-language-models-to-orchestrate/fig16.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/fig16.png
    caption: "합성 데이터의 탐색 길이와 역할별 토큰 수 및 데이터셋별 완료 판정 비율"
    page: 36
    bbox_norm: [0.0899, 0.601, 0.9101, 0.7904]
    strategy: manual
    curated: false
  - id: fig17
    label: Figure 17
    kind: figure
    file: assets/wu-2026-training-language-models-to-orchestrate/fig17.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/fig17.png
    caption: "가린 블록의 위치와 개수에 따른 음의 로그 가능도 및 엔트로피 변화"
    page: 39
    bbox_norm: [0.0921, 0.0998, 0.9079, 0.3294]
    strategy: caption-region
    curated: false
  - id: fig18
    label: Figure 18
    kind: figure
    file: assets/wu-2026-training-language-models-to-orchestrate/fig18.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/fig18.png
    caption: "생성 토큰 수가 비슷할 때 LOrE와 RC 및 여러 RSA 설정의 점수 비교"
    page: 48
    bbox_norm: [0.0921, 0.0998, 0.9079, 0.6114]
    strategy: caption-region
    curated: false
  - id: tab01
    label: Table 1
    kind: table
    file: assets/wu-2026-training-language-models-to-orchestrate/tab01.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/tab01.png
    caption: "공개 가중치 모델 4종의 추론 방식별 성적과 TCSBench 조율 오류 비율"
    page: 8
    bbox_norm: [0.1487, 0.1957, 0.848, 0.3157]
    strategy: manual
    curated: false
  - id: tab02
    label: Table 2
    kind: table
    file: assets/wu-2026-training-language-models-to-orchestrate/tab02.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/tab02.png
    caption: "조율 학습 전후에 같은 모델로 직접 답하거나 병렬 탐색했을 때의 점수"
    page: 11
    bbox_norm: [0.1095, 0.0997, 0.5719, 0.322]
    strategy: manual
    curated: false
  - id: tab03
    label: Table 3
    kind: table
    file: assets/wu-2026-training-language-models-to-orchestrate/tab03.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/tab03.png
    caption: "다섯 벤치마크에서 기본 모델과 LOrE의 두 학습 단계별 점수"
    page: 12
    bbox_norm: [0.1823, 0.1406, 0.8136, 0.2845]
    strategy: table-region
    curated: false
  - id: tab04
    label: Table 4
    kind: table
    file: assets/wu-2026-training-language-models-to-orchestrate/tab04.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/tab04.png
    caption: "9B 모델에 적용한 학습법과 평가 시 추론 방식에 따른 순위 변화"
    page: 14
    bbox_norm: [0.538, 0.1003, 0.9079, 0.3261]
    strategy: table-region
    curated: false
  - id: tab05
    label: Table 5
    kind: table
    file: assets/wu-2026-training-language-models-to-orchestrate/tab05.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/tab05.png
    caption: "중간 학습을 생략한 LOrE와 PARL 및 학습한 RC의 비교"
    page: 16
    bbox_norm: [0.0915, 0.1957, 0.4984, 0.3258]
    strategy: manual
    curated: false
  - id: tab06
    label: Table 6
    kind: table
    file: assets/wu-2026-training-language-models-to-orchestrate/tab06.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/tab06.png
    caption: "TCSBench에서 조율 모델과 실행 모델을 교체한 조합별 성적"
    page: 16
    bbox_norm: [0.5132, 0.2098, 0.8969, 0.3429]
    strategy: table-region
    curated: false
  - id: tab07
    label: Table 7
    kind: table
    file: assets/wu-2026-training-language-models-to-orchestrate/tab07.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/tab07.png
    caption: "탐색 보너스 지급 기간과 컨텍스트 재사용에 따른 9B 모델의 점수"
    page: 17
    bbox_norm: [0.526, 0.1064, 0.9079, 0.2638]
    strategy: table-region
    curated: false
  - id: tab08
    label: Table 8
    kind: table
    file: assets/wu-2026-training-language-models-to-orchestrate/tab08.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/tab08.png
    caption: "병렬 실행 횟수를 유지하면서 서로 다른 방향의 수를 제한한 결과"
    page: 19
    bbox_norm: [0.5539, 0.5101, 0.8807, 0.6073]
    strategy: manual
    curated: false
  - id: tab09
    label: Table 9
    kind: table
    file: assets/wu-2026-training-language-models-to-orchestrate/tab09.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/tab09.png
    caption: "ArxivMath에서 모델과 추론 방식별 실제 생성 토큰 수의 중앙값과 평균"
    page: 49
    bbox_norm: [0.0915, 0.1679, 0.9085, 0.2727]
    strategy: manual
    curated: false
  - id: tab10
    label: Table 10
    kind: table
    file: assets/wu-2026-training-language-models-to-orchestrate/tab10.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/tab10.png
    caption: "IMO-ProofBench 답안 180개를 채점한 모델별 평균 점수와 기준 모델과의 상관계수"
    page: 61
    bbox_norm: [0.2337, 0.1406, 0.7618, 0.2606]
    strategy: table-region
    curated: false
  - id: tab11
    label: Table 11
    kind: table
    file: assets/wu-2026-training-language-models-to-orchestrate/tab11.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/tab11.png
    caption: "세 채점 모델이 평가한 TCSBench의 9B 모델 학습 단계별 점수"
    page: 61
    bbox_norm: [0.3301, 0.3157, 0.665, 0.4066]
    strategy: manual
    curated: false
  - id: tab12
    label: Table 12
    kind: table
    file: assets/wu-2026-training-language-models-to-orchestrate/tab12.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/tab12.png
    caption: "PARL의 병렬 실행 수에 따른 문제당 평균 생성 토큰 수와 LOrE의 점수 비교"
    page: 63
    bbox_norm: [0.2706, 0.3519, 0.7294, 0.4712]
    strategy: table-region
    curated: false
  - id: tab13
    label: Table 13
    kind: table
    file: assets/wu-2026-training-language-models-to-orchestrate/tab13.png
    raw: raw/papers/wu-2026-training-language-models-to-orchestrate-figures/tab13.png
    caption: "벤치마크별 채점 모델과 추론 강도 및 채점 방식"
    page: 63
    bbox_norm: [0.183, 0.7273, 0.8137, 0.8359]
    strategy: manual
    curated: false
---

## 한 줄 요약 (One-line Summary)

LOrE는 다음에 조사할 풀이 방향을 고르는 모델을 합성 예시와 여러 턴에 걸친 강화학습으로 훈련해 수학과 이론 전산학 문제에서 추론 후반까지 새로운 시도를 이어 가게 한다.

## 1. 자료 정보 (Document Information)

- Ian Wu 외 7명, Carnegie Mellon University, UC Berkeley, Amazon AGI SF Lab
- [arXiv 2612.13552v1](https://arxiv.org/pdf/2612.13552v1), 2026년 12월 8일, 63쪽
- 기본 모델은 Qwen3.5-9B와 Qwen3.6-27B다. 논문 1쪽에 [코드 저장소](https://github.com/IanYHWu/LOrE)를 명시했다.

## 2. 주요 기여 (Key Contributions)

chain-of-thought는 최종 답변을 쓰기 전에 중간 추론을 텍스트로 전개하는 방식이다. 저자들은 추론이 길어지면서 기존 접근을 발전시키거나 검증하는 데 점점 더 많은 비중을 쓰는 현상을 exploration contraction이라고 부른다.

- TCSBench는 STOC와 FOCS의 2026년 논문 60편에서 만든 평가용 증명 문제 120개다. 증명 작성과 전략 설계가 각각 60개다. 별도의 TCSTraining 약 3,500문제를 학습에 썼다(부록 A).
- Qwen3.5-9B가 7점 만점에 5점 미만을 받은 추론 기록 32개를 토큰 수로 8등분했다. 새 방향을 탐색하는 비율은 첫 구간 58%에서 마지막 구간 5% 미만으로 줄었다(그림 2, 부록 D).
- 조율을 별도로 학습하지 않은 4개 모델에서는 병렬 탐색을 지시해도 중복이나 조기 종료가 잦았다. Qwen3.5-9B가 제안한 방향 중 46.5%가 중복이었고 실패한 실행의 66.4%는 일찍 끝났다(표 1).

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

### 탐색과 실행의 분리

harness는 모델 호출 순서와 호출 사이에 전달할 정보를 관리하는 실행 환경이다. LOrE에서 orchestrator는 문제와 누적 컨텍스트를 읽고 탐색 방향을 한 번에 제안하는 조율 모델이다. executor는 배정된 방향 하나를 조사하고 결과를 요약하는 실행 모델이다.

1. 조율 모델은 첫 턴에 빈 기록에서 시작해 한 번의 순차 추론으로 최대 5개 방향을 작성한다.
2. 실행 모델들은 이전 턴까지의 기록과 각자 맡은 방향을 읽고 병렬로 작업한다. 같은 턴의 다른 실행 결과는 보지 못한다.
3. 방향과 결과 요약을 짝지어 기록에 추가한다. 종료를 선택하거나 턴 한도에 도달하면 조율 모델이 답안 작성용 프롬프트로 바꾸어 답한다(7쪽 식 1~3, 부록 I).

부록 K의 두 색 칠하기 예시에서 실행 모델은 같은 색이 연속으로 나타나는 길이를 세어 필요조건을 얻었다. 이 조건만으로 소수 7을 배제할 수 없다는 한계도 남긴다. 따라서 다음 턴은 무엇을 확인했고 어떤 경우가 남았는지 구분할 수 있다.

### 합성 데이터와 강화학습

midtraining은 이 논문에서 강화학습에 앞서 합성한 역할별 예시로 모델을 학습하는 단계다. 자료 생성 시 최대 5개 후보 중 중복을 제외하고 예상 기여도가 높은 방향을 최대 3개 실행한다. DeepSeek-V4-Flash-0731이 각 방향을 조사하고 별도 판정에서 참고 답안과 누적 결과를 대조한다.

채택한 답안이 나오면 각 턴 당시의 정보와 후보 선택 및 기각 근거로 조율 과정을 다시 작성한다. 후보를 처음 제안한 모델의 중간 추론과 이후 턴의 결과는 제공하지 않는다. 조율 약 3만 건, 실행 약 5만 건, 답안 약 6,500건을 학습했다(4절, 부록 B).

rollout은 한 문제에서 탐색부터 답안 생성까지 모델을 실행해 얻는 표본이다. 강화학습에서는 중간 학습을 마친 실행 모델을 고정하고 조율 모델의 방향 선택과 답안 작성을 함께 최적화한다(5절, 부록 N).

| 설정 | 조건 |
|---|---|
| 학습 문제 | TCSTraining과 FineProofs의 중간 학습 제외분, ArXivMath-Training |
| 최적화 | CISPO 약 200단계, 문제당 8개 rollout, 최대 8턴, 턴당 최대 5개 방향 |
| 탐색 보너스 | 첫 100단계에만 유용하고 중복되지 않은 방향당 0.05점, 턴당 최대 0.25점 |
| 컨텍스트 재사용 | 최대 3턴까지 기록하고 시작 깊이는 0, 1, 2턴 가운데 균등 샘플링 |
| 평가 | 기본 최대 12턴, 중간 시점 비교에서는 아직 탐색 중인 모델에 즉시 답안 작성 지시 |

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

표 3에서 TCSBench와 IMO-ProofBench는 부분 점수를 백분율로 환산한 평균이며 나머지는 최종 답의 정확도다. HLE-Diamond는 이미지 문항과 지식 범주를 제외한 추론 문제 347개로 평가했다.

| 모델과 추론 방식 | TCSBench | ArxivMath | IMO-ProofBench | FrontierScience Olympiad | HLE-Diamond |
|---|---:|---:|---:|---:|---:|
| Qwen3.5-9B 직접 추론 | 11.1% | 20.8% | 25.8% | 54.3% | 4.6% |
| LOrE-MidT-9B | 26.7% | 29.9% | 51.7% | 62.3% | 12.4% |
| LOrE-RL-9B | 34.2% | 40.6% | 62.2% | 66.7% | 13.3% |
| Qwen3.6-27B 직접 추론 | 21.3% | 34.7% | 44.8% | 68.3% | 11.5% |
| LOrE-MidT-27B | 52.9% | 56.2% | 83.6% | 71.0% | 22.8% |
| LOrE-RL-27B | 56.7% | 64.6% | 82.5% | 74.0% | 26.5% |

표 2는 LOrE-MidT-9B의 TCSBench와 IMO-ProofBench 점수를 각각 27.3%, 52.8%로 보고한다. 위 표는 학습 단계별 비교를 위해 표 3의 값을 그대로 썼다. 27B는 IMO-ProofBench에서 강화학습 후 1.1%p 하락했다.

### 구성 요소와 탐색 다양성

ablation은 학습이나 실행 조건을 일부 바꿔 각 요소의 영향을 측정하는 실험이다. 아래는 표 4, 5, 7, 8의 비교다. 마지막 세 행은 각 턴의 실행 횟수를 유지한 채 서로 다른 방향의 수를 바꿨다.

| 9B 설정 | TCSBench | ArxivMath | IMO-ProofBench |
|---|---:|---:|---:|
| 중간 학습 후 일반 강화학습, 직접 추론 | 28.6% | 23.6% | 45.9% |
| 중간 학습 후 일반 강화학습, LOrE 실행 | 30.2% | 33.7% | 55.8% |
| LOrE-RL 직접 추론 | 21.2% | 21.9% | 40.5% |
| 중간 학습 생략 후 LOrE 강화학습 | 13.4% | 21.9% | 32.2% |
| PARL | 19.0% | 12.5% | 29.4% |
| 학습한 RC | 29.9% | 22.9% | 51.1% |
| 탐색 보너스 없음 | 31.8% | 33.3% | 55.9% |
| 탐색 보너스 상시 지급 | 32.1% | 34.1% | 60.3% |
| 컨텍스트 재사용 없이 최대 5턴 학습 | 34.5% | 37.5% | 62.2% |
| 한 방향만 남기고 복제 | 29.0% | 32.6% | 57.8% |
| 두 방향까지 남기고 복제 | 31.8% | 36.8% | 61.9% |
| LOrE-RL 기본 설정 | 34.2% | 40.6% | 62.2% |

ArxivMath에서 한 방향을 반복하면 기본 설정보다 정확도가 8.0%p 낮다. 반면 턴당 실행 횟수를 줄이고 턴 수를 늘린 그림 10의 실험은 병렬 탐색의 폭과 순차 탐색의 깊이를 비교한다. 두 실험은 통제한 조건이 다르다.

- 9B에서 턴당 평균 방향 수는 중간 학습 후 2.7개에서 강화학습 후 4.5개로 늘었고 평균 탐색 길이는 6.8턴에서 7.6턴으로 늘었다(그림 8).
- 27B 조율 모델과 DeepSeek-V4-Flash를 조합하면 TCSBench 68.2%, Inkling-2-Small을 실행에 쓰면 74.1%다. 각 실행 모델이 조율까지 맡았을 때는 각각 61.3%, 69.0%다(표 6).
- TCSBench와 ArxivMath에서 평균 생성량이 100만 토큰을 넘는 구간에서도 점수가 올랐다. 9B의 문제당 평균 생성량은 각각 134만 토큰과 146만 토큰이다(그림 7, 표 12).

## 5. 한계와 향후 과제 (Limitations and Future Work)

- ArxivMath에서 LOrE-RL-27B가 잘못된 접근을 포기한 뒤 새 접근으로 옮겨 간 비율은 원래 접근을 시도한 시점이 1~3턴이면 87%, 7턴부터 9턴 사이면 51%였다(그림 13).
- 7턴 이후 재개한 실험에서 현재 접근이 틀렸다고 알려 줘도 포기율은 36%에서 44%로 올랐다. 초반에 힌트 없이 얻은 59%보다 낮다(그림 14).
- 실행 오류가 후속 탐색에 전달될 수 있다. 저자들은 유용한 결과를 선별해 컨텍스트를 관리하는 방법과 방향별 기여도에 맞춘 보상 배분을 후속 과제로 제시한다(7절).

## 6. 관련 연구 (Related Work)

- [[agents/zhang-2026-recursive-language-models|Recursive Language Models]]는 긴 입력을 외부에 두고 필요한 부분을 재귀 호출로 처리한다. 이 논문 2절에서 여러 호출에 추론을 분배하는 선행 연구로 소개한다.
- [[agents/cemri-2025-why-do-multi-agent-llm-systems|MAST]]는 멀티에이전트 실행의 실패 유형을 분류한다. LOrE의 조기 종료와 중복 위임을 해석할 때 함께 볼 수 있다.

## 7. 용어집 (Glossary)

| 용어 | 뜻 |
|---|---|
| LOrE | Learning to Orchestrate Exploration의 약어로 탐색 방향을 선택하고 결과를 종합하는 모델의 학습법 |
| exploration contraction | 추론이 진행되면서 새 전략에 쓰는 비율이 줄어드는 현상 |
| back-generation | 조율 모델이 직접 상당 부분 조사한 방향을 다시 위임하는 현상 |
| key direction | 실행 결과가 채점 기준 한 항목 이상에 명시적으로 기여한 방향 |
| unsound approach | 실행이 정확해도 문제를 풀 수 없는 접근 |

## 8. 그림 후보 (Figure Candidates)

| id | page | caption | strategy | 추천 |
|---|---|---|---|---|
| fig01 | 1 | 단일 추론과 LOrE의 탐색 범위 및 생성 토큰 수에 따른 세 벤치마크 평균 점수 차이 | manual | 보관 |
| fig02 | 5 | TCSBench 오답에서 추론 구간별로 새 방향에 쓴 비율과 앞부분을 가렸을 때의 엔트로피 변화 | caption-region | 보관 |
| fig03 | 6 | 단일 추론과 RC, RSA에서 추론이 길어질 때 새 방향의 비중이 줄어드는 양상 | caption-region | 보관 |
| fig04 | 7 | 조율 모델이 방향을 제안하고 병렬 실행 결과를 모아 다음 탐색이나 최종 답변을 결정하는 과정 | manual | ★ wiki 권장 (실행 구조) |
| fig05 | 10 | 후보를 제안한 추론은 버리고 선택 근거를 다시 작성하는 합성 학습 데이터 생성 절차 | caption-region | 보관 |
| fig06 | 11 | TCSBench에서 9B 모델의 학습 단계별 턴당 평균 새 방향 수 | caption-region | 보관 |
| fig07 | 13 | 9B와 27B 모델의 학습 단계별 평균 생성 토큰 수와 세 벤치마크 점수 | caption-region | ★ wiki 권장 (토큰 예산) |
| fig08 | 14 | 9B 모델의 학습 단계에 따른 조율 오류 비율과 턴당 방향 수 및 탐색 턴 수 | caption-region | 보관 |
| fig09 | 17 | 조율과 실행, 답안 작성 중 한 역할의 학습을 생략했을 때의 점수 하락 폭 | caption-region | 보관 |
| fig10 | 19 | 턴당 실행 방향 수를 1개, 3개, 5개로 제한하고 탐색 길이를 조절한 결과 | caption-region | 보관 |
| fig11 | 20 | 성공한 탐색에서 기준 턴 이후 핵심 방향이 나타난 비율과 그중 새 방향의 비중 | caption-region | 보관 |
| fig12 | 21 | ArxivMath에서 독립적으로 반복한 전체 실행 수에 따른 한 번 이상 정답을 얻을 확률 | caption-region | 보관 |
| fig13 | 21 | 27B 모델이 ArxivMath에서 잘못된 접근을 포기하는 비율과 이후 새 접근을 선택한 비율 | caption-region | ★ wiki 권장 (탐색 한계) |
| fig14 | 22 | 잘못된 접근을 알려 주는 힌트 유무와 재개 시점에 따른 포기율 | caption-region | 보관 |
| fig15 | 36 | 합성 데이터 생성 과정에서 제안한 후보 수와 선별 후 실행에 넘긴 방향 수 | caption-region | 보관 |
| fig16 | 36 | 합성 데이터의 탐색 길이와 역할별 토큰 수 및 데이터셋별 완료 판정 비율 | manual | 보관 |
| fig17 | 39 | 가린 블록의 위치와 개수에 따른 음의 로그 가능도 및 엔트로피 변화 | caption-region | 보관 |
| fig18 | 48 | 생성 토큰 수가 비슷할 때 LOrE와 RC 및 여러 RSA 설정의 점수 비교 | caption-region | 보관 |
| tab01 | 8 | 공개 가중치 모델 4종의 추론 방식별 성적과 TCSBench 조율 오류 비율 | manual | 보관 |
| tab02 | 11 | 조율 학습 전후에 같은 모델로 직접 답하거나 병렬 탐색했을 때의 점수 | manual | 보관 |
| tab03 | 12 | 다섯 벤치마크에서 기본 모델과 LOrE의 두 학습 단계별 점수 | table-region | 보관 |
| tab04 | 14 | 9B 모델에 적용한 학습법과 평가 시 추론 방식에 따른 순위 변화 | table-region | 보관 |
| tab05 | 16 | 중간 학습을 생략한 LOrE와 PARL 및 학습한 RC의 비교 | manual | 보관 |
| tab06 | 16 | TCSBench에서 조율 모델과 실행 모델을 교체한 조합별 성적 | table-region | 보관 |
| tab07 | 17 | 탐색 보너스 지급 기간과 컨텍스트 재사용에 따른 9B 모델의 점수 | table-region | 보관 |
| tab08 | 19 | 병렬 실행 횟수를 유지하면서 서로 다른 방향의 수를 제한한 결과 | manual | 보관 |
| tab09 | 49 | ArxivMath에서 모델과 추론 방식별 실제 생성 토큰 수의 중앙값과 평균 | manual | 보관 |
| tab10 | 61 | IMO-ProofBench 답안 180개를 채점한 모델별 평균 점수와 기준 모델과의 상관계수 | table-region | 보관 |
| tab11 | 61 | 세 채점 모델이 평가한 TCSBench의 9B 모델 학습 단계별 점수 | manual | 보관 |
| tab12 | 63 | PARL의 병렬 실행 수에 따른 문제당 평균 생성 토큰 수와 LOrE의 점수 비교 | table-region | 보관 |
| tab13 | 63 | 벤치마크별 채점 모델과 추론 강도 및 채점 방식 | manual | 보관 |
