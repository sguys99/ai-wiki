---
title: "SuperSONIC: Scaling and Unifying Perceptive Skills for Humanoid Loco-manipulation"
type: article
year: 2026
category: physical-ai
raw_path: raw/articles/nvlabs-2026-supersonic-scaling-and-unifying-perceptive.md
raw_filename: "nvlabs-2026-supersonic-scaling-and-unifying-perceptive.md"
source_collection: external
author: "NVIDIA Research"
publisher: "NVIDIA GEAR"
url: "https://nvlabs.github.io/SuperSONIC/"
rendered_path: raw/articles/nvlabs-2026-supersonic-scaling-and-unifying-perceptive/rendered.md
tags: [physical-ai, humanoid, rl-control, manipulation]
figures:
  - id: fig01
    file: assets/nvlabs-2026-supersonic-scaling-and-unifying-perceptive/fig01.jpg
    raw: raw/articles/nvlabs-2026-supersonic-scaling-and-unifying-perceptive-figures/fig01.jpg
    caption: "계단을 내려오는 G1의 머리 카메라와 양팔 및 그리퍼"
    strategy: fetched
    curated: false
---

## 한 줄 요약 (One-line Summary)

SuperSONIC 프로젝트 페이지는 Unitree G1이 지시문(instruction)과 화면 속 점을 받아 물체를 옮기고 계단을 지나는 과정을 보여 주며, 영상 속 동작을 실제 시험과 시뮬레이션의 채점 기준에 연결한다.

## 1. 자료 정보 (Document Information)

| 항목 | 내용 |
|---|---|
| 제작 | NVIDIA GEAR, 2026년 12월 |
| 출처 | [프로젝트 페이지](https://nvlabs.github.io/SuperSONIC/) |
| 보관 범위 | 최초 추출 본문과 정지 이미지, 같은 페이지의 탭과 대화 상자를 펼친 추가 추출본 `raw/articles/nvlabs-2026-supersonic-scaling-and-unifying-perceptive/rendered.md` |
| 통합 해설 | [[physical-ai/luo-2026-supersonic-scaling-and-unifying-perceptive|SuperSONIC]] |

동영상은 원문 링크로 보관했다. 수집 시점에 페이지는 코드와 태블릿 앱 공개를 예고했다.

## 2. 주요 기여 (Key Contributions)

사람과 비슷한 몸 구조를 지닌 로봇을 humanoid라고 한다. 이 페이지는 사람이 화면에 점을 지정할 때와 상위 모델이 같은 인터페이스를 사용할 때 한 humanoid가 어떻게 여러 작업을 이어 가는지 설명한다.

- 아파트 정리 사례에는 바닥에 있는 병과 냅킨 버리기, 식기 운반, 침대의 열쇠를 찾아 가방에 담기가 등장한다.
- API를 쓰는 GPT-6 Astra는 이동 구간 8개를 거쳐 7.5분에 배달 5건을 끝냈다.
- 사람용 화면을 쓰는 Skydive는 장난감, 과일, 쓰레기 총 6개를 7.7분에 분류했다.

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

policy는 입력을 바탕으로 다음에 실행할 명령을 정하는 함수다. System 2가 스킬과 목표를 고르면 System 1의 policy가 1.6초 분량인 80단계를 예측한다. System 0는 센서 피드백을 반영해 관절 29개의 목표를 초당 50회 갱신한다.

| 페이지 구역 | 확인할 관계 |
|---|---|
| Training data | 실제 집기 20,660건에서 모의 집기 185,504건을 확보하고 외관을 바꿔 1,531,465건으로 확장했다 |
| Training the base policy | 몸이 옆으로 밀려도 다음 발을 놓을 계단 위치는 고정한다. 현재 골반에서 본 상대 위치가 달라진다 |
| From vision to action | 손잡이 표식을 유지한 채 열기와 닫기를 바꿀 수 있다. 계단 영상 상단에 고정한 표식은 전진 방향을 뜻한다 |
| Agentic control | 소파에 가려진 탁자로 가기 위해 소파 옆을 먼저 경유한다 |

학습 자료의 시간은 집계 범위에 따라 다르다. 실제 시연 데이터(demonstration) 1,467.5시간은 집기와 놓기 1,257.4시간 및 열고 닫기 210.1시간의 합이다. 여기에 모의 시연 8,827.9시간과 대화형 조작 및 일어서기 170.5시간을 더하면 논문 그림 3의 10,466시간과 일치한다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

| 시험 | 결과 | 성공을 세는 단위 |
|---|---|---|
| 탁자, 바닥, 여러 높이의 받침면에서 집기 | 각각 94%, 78%, 87% | 조건별 100회, 자율 재시도 최대 2회 |
| 지정 지점에 놓기, 문이나 서랍 열기 | 각각 88%, 78% | 100회와 105회, 같은 재시도 조건 |
| 실제 이동 | 178/184회 | 목표 반경 1.7 m 이내에 정지하고 중대 충돌과 5초 초과 정지를 피한다 |
| 계단 전체 통과 | 실험실 99/100회, 현장 171/176회 | 구간 전체를 한 번에 완료한다 |
| 누운 자세에서 일어서기 | 40/40회 | 시뮬레이션에서 엎드림, 바로 누움, 임의 자세를 시험했다 |

프로젝트 페이지의 성공률 막대는 flow matching 방식의 추가 학습 전후를 비교한다. 이 방식은 잡음에서 출발해 명령과 미래 영상을 함께 복원하는 방향을 학습한다. 모의 바닥 놓기 성공률은 66.6%에서 96.4%로 올랐고 탁자 놓기는 88.8%에서 95.7%로 올랐다.

## 5. 한계와 향후 과제 (Limitations and Future Work)

집기 예시 영상은 걷는 구간 42초를 생략했다. 이동 영상의 경유지는 촬영 후 복원했고 두 상위 모델의 시연은 3배속이다. 여러 스킬을 연결한 두 사례의 소요 시간과 개별 스킬의 반복 시험을 구분해야 한다.

## 6. 관련 연구 (Related Work)

- [기술 보고서](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf)의 7절과 부록 E, H에 성공 조건과 반복 횟수가 있다.
- [[physical-ai/luo-2025-sonic-supersizing-motion-tracking|SONIC]]은 조향 및 일어서기 비교의 기준이 된 컨트롤러다.

## 7. 용어집 (Glossary)

| 용어 | 뜻 |
|---|---|
| motion token | 몸 전체가 움직이는 방식을 표현하는 토큰 |
| intention token | 손과 신체 부위가 도달할 목표 등을 표현하는 토큰 |
| visual target | 지시문이 가리키는 대상이나 장소를 나타내는 화면 속 점 |

## 8. 그림 후보 (Figure Candidates)

| id | caption | strategy | 추천 |
|---|---|---|---|
| fig01 | 계단을 내려오는 G1의 머리 카메라와 양팔 및 그리퍼 | fetched | 보관 |
