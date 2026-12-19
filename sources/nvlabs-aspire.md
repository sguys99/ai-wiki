---
title: "ASPIRE: Agentic /Skills Discovery for Robotics"
type: repo
year: 2026
category: physical-ai
raw_path: raw/repos/nvlabs-aspire.md
raw_filename: "nvlabs-aspire.md"
source_collection: external
org: "NVlabs"
repo: "ASPIRE"
url: "https://github.com/NVlabs/ASPIRE"
license: "Apache-2.0"
tags: [physical-ai, robot-learning, manipulation, sim2real]
figures:
  - id: fig01
    kind: figure
    file: assets/nvlabs-aspire/skill_discovery.gif
    raw: https://github.com/NVlabs/ASPIRE/blob/main/assets/media/skill_discovery.gif
    caption: "시뮬레이션과 실제 로봇에서 스킬을 발견하는 과정"
    strategy: manual
    curated: false
  - id: fig02
    kind: figure
    file: assets/nvlabs-aspire/success_vs_api_cost.gif
    raw: https://github.com/NVlabs/ASPIRE/blob/main/assets/media/success_vs_api_cost.gif
    caption: "코딩 모델 12종의 API 비용과 성공률 비교"
    strategy: manual
    curated: false
  - id: fig03
    kind: figure
    file: assets/nvlabs-aspire/benchmark_results.gif
    raw: https://github.com/NVlabs/ASPIRE/blob/main/assets/media/benchmark_results.gif
    caption: "세 벤치마크에서 모델별 성공률 비교"
    strategy: manual
    curated: false
---

## 한 줄 요약 (One-line Summary)

NVlabs의 ASPIRE 저장소는 코딩 에이전트가 시뮬레이션에서 제어 코드를 수정하는 절차와 실제 양팔 로봇에서 과제를 수행하는 지침을 구분해 제공한다.

## 1. 자료 정보 (Document Information)

2026년 12월 19일에 [NVlabs/ASPIRE](https://github.com/NVlabs/ASPIRE)의 main 브랜치 README를 수집했다. 6월 공개 이후 10월에 v1.0을 발표했다. NVIDIA 소유분과 프로젝트 라이선스에 따라 기여한 부분에 Apache-2.0이 적용된다. 외부 구성 요소에는 각자의 조건이 적용된다.

## 2. 주요 기여 (Key Contributions)

Claude Code와 Codex에서 같은 시뮬레이션 절차를 시작할 수 있다. 반복 디버깅은 실행 기록을 바탕으로 프로그램을 고치고, evosearch는 서로 다른 해결 전략을 가진 후보 프로그램을 비교한다. 실제 로봇에서는 현재 장면을 다시 확인하고 접촉과 복구 방법을 기술한 과제별 스킬을 이용한다.

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

Quick Start의 예시는 LIBERO-Pro의 `libero_goal_swap` 10개 과제를 실행 대상으로 삼는다. `docs/host-setup.md`는 CUDA, uv, 접근 승인이 필요한 SAM3 가중치와 Hugging Face 토큰을 다룬다. 실행 전에 필요한 GPU와 서비스, 소요 시간, seed 분할과 출력 위치를 보고하고 승인을 기다리도록 안내한다.

| README에서 선택한 실험 | 안내 경로 |
|---|---|
| LIBERO-Pro와 Robosuite 코드 수정 | main의 `iterative-debugging/` |
| BEHAVIOR-1K | main의 `iterative-debugging/behavior/` |
| LIBERO-Pro와 Robosuite 후보 탐색 | main의 `evosearch/` |
| LIBERO 전이, 라이브러리 크기, 추론 비용, Robosuite 디버깅 토큰 실험 | v0.1의 `aspire/sim/.claude/` 아래 실험별 문서 |
| 실제 YAM 시연 | main의 `docs/system2.md`와 `examples/yam_real/`의 과제별 문서 |

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

Model Scaling 절은 LIBERO-Pro 10개 과제에서 GPT-6 Luna 15%, Claude Opus 5.5 99%로 보고한다. News의 80개 과제 평균 99%와는 실험 범위가 다르다. 접시 앞에 장애물이 있을 때 Opus 5.5는 장애물을 치우고 Astra는 접시를 들어 옮겼다.

## 5. 한계와 향후 과제 (Limitations and Future Work)

README는 추가한 세 조작 절차가 시연 세션에서 정리한 지침이라고 밝힌다. 예를 들어 병뚜껑이 입구에 자리 잡은 모습만으로 끝까지 조였다고 판정할 수 없다.

생성한 Python은 모듈을 자유롭게 불러올 수 있다. 실행 감시 프로세스에는 샌드박스 기능이 없으므로 민감한 파일과 인증 정보를 분리한 호스트에서 네트워크를 제한해야 한다. 시뮬레이션 에이전트에는 실제 장비 접근 권한을 주지 않는다.

## 6. 관련 연구 (Related Work)

[논문](https://arxiv.org/pdf/2607.00272) 부록 G는 폴더별 역할을 설명하고 [프로젝트](https://research.nvidia.com/labs/gear/aspire/)에서는 수정 전후 장면을 비교할 수 있다.

## 7. 용어집 (Glossary)

| 용어 | 뜻 |
|---|---|
| iterative-debugging | 실패를 진단하고 제어 코드를 고쳐 검증하는 절차 |
| evosearch | 여러 후보를 실행하고 다음 후보를 생성하는 탐색 절차 |
| System 2 | 실제 로봇에서 다음 동작을 선택하고 결과를 확인하는 에이전트 |

## 8. 그림 후보 (Figure Candidates)

| id | page | caption | strategy | 추천 |
|---|---|---|---|---|
| fig01 | 해당 없음 | 시뮬레이션과 실제 로봇에서 스킬을 발견하는 과정 | manual | 보관 |
| fig02 | 해당 없음 | 코딩 모델 12종의 API 비용과 성공률 비교 | manual | 보관 |
| fig03 | 해당 없음 | 세 벤치마크에서 모델별 성공률 비교 | manual | 보관 |
