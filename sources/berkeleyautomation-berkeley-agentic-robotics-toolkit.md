---
title: "Berkeley Agentic Robotics Toolkit (BART)"
type: repo
year: 2026
category: physical-ai
raw_path: raw/repos/berkeleyautomation-berkeley-agentic-robotics-toolkit.md
raw_filename: "berkeleyautomation-berkeley-agentic-robotics-toolkit.md"
source_collection: external
org: "BerkeleyAutomation"
repo: "Berkeley-Agentic-Robotics-Toolkit"
url: "https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit"
revision: "a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31"
fetched_at: "2026-12-31"
readme_blob_sha: "15df3f42746abfefa0f891579aff14de6b961968"
license: "Apache-2.0 / MIT (모듈별 적용)"
tags: [physical-ai, manipulation, simulator, robot-learning]
figures:
  - id: fig01
    label: "Card stacking"
    kind: figure
    raw: https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/media/bart_splash_card_stacking.webp
    caption: "양팔 작업대에서 카드를 연속으로 쌓은 시연"
    strategy: manual
    curated: false
  - id: fig02
    label: "Overview"
    kind: figure
    raw: https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/media/IMG_7942.PNG
    caption: "시뮬레이션 구성부터 벤치마크까지 여섯 가지 활용 분야"
    strategy: manual
    curated: false
  - id: fig03
    label: "Real-to-sim"
    kind: figure
    raw: https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/media/real2sim2real_720.gif
    caption: "사람의 카드 쌓기 시연과 시뮬레이션, 실제 로봇의 실행"
    strategy: manual
    curated: false
  - id: fig04
    label: "Syringe packing"
    kind: figure
    raw: https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/media/graph_as_policy_output_syringe_packing.gif
    caption: "두 팔로 수거함을 잡고 주사기를 옮기는 과정"
    strategy: manual
    curated: false
  - id: fig05
    label: "Policy graph"
    kind: figure
    raw: https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/media/graph_as_policy_syringe_packing_graph.svg
    caption: "주사기 선택으로 복귀하는 정상 경로와 실패 복구 경로"
    strategy: manual
    curated: false
  - id: fig06
    label: "Self-learning"
    kind: figure
    raw: https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/media/agentic_self_learning_learning_curves.png
    caption: "일곱 과제의 반복별 평가 성공률과 단계별 점수"
    strategy: manual
    curated: false
  - id: fig07
    label: "ARISE Harness"
    kind: figure
    raw: https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/media/arise_harness_practice.gif
    caption: "사각 너트를 핀에 끼우는 연습과 성공률 변화"
    strategy: manual
    curated: false
  - id: fig08
    label: "Agentic Data Curation"
    kind: figure
    raw: https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/media/agentic_data_curation_output_coffee.gif
    caption: "시연 데이터 정리 전후의 커피 캡슐 삽입과 뚜껑 닫기"
    strategy: manual
    curated: false
  - id: fig09
    label: "Agentic Gripper Design"
    kind: figure
    raw: https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/media/agentic_gripper_design_overview.png
    caption: "수조 바닥의 물체를 꺼내는 그리퍼와 제어 코드의 공동 설계"
    strategy: manual
    curated: false
  - id: fig10
    label: "VABAR"
    kind: figure
    raw: https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/media/vabar_task_classes.jpg
    caption: "공구 걸기를 포함한 여섯 가지 평가 과제"
    strategy: manual
    curated: false
---

## 한 줄 요약 (One-line Summary)

BART는 코딩 에이전트가 로봇 작업을 시뮬레이션으로 재현하고 제어 프로그램을 작성해 시험할 수 있도록 일곱 개 프로젝트를 모은 도구 모음이다.

## 1. 자료 정보 (Document Information)

Berkeley AUTOLab과 협력 연구진이 개발한 [BART](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/README.md)의 베타 버전이다. 2026년 12월 31일에 커밋 `a8d434c8220c`의 README 전문을 수집했다. 같은 커밋의 보조 문서는 `raw/repos/berkeleyautomation-berkeley-agentic-robotics-toolkit/`에 보관했다.

- `docs/setup.md`에 모듈별 요구 사항과 설치 명령이 있다.
- `AGENTS.md`는 모듈의 입출력과 실행 규칙을 설명한다. 원문은 위키의 작업 지침과 구별하도록 `AGENTS.md.txt`로 보관했다.
- `.claude/skills/` 아래의 영상 재구성, 그래프 생성, 벤치마크 안내서 세 편에 예제 명령과 완료 기준이 있다.

## 2. 주요 기여 (Key Contributions)

policy는 로봇이 현재 입력에 따라 다음 동작을 정하는 규칙이다. BART에서는 코딩 에이전트가 작업 지시문(instruction)을 받아 로봇 스킬의 실행 순서를 그래프로 표현하거나 시연 데이터(demonstration)로 신경망을 학습한다.

| 모듈 | 입력 | 결과 |
|---|---|---|
| RoboSimStudio | 작업 영상과 프롬프트 | 물리 시뮬레이션 환경 |
| Graph-as-Policy | 작업을 설명하는 문장 | 검사를 거쳐 실행할 수 있는 policy 그래프 |
| open-robot-skills | 그래프에서 참조하는 기능 | 로봇 스킬과 도구 묶음 |
| agentic-self-learning | 시뮬레이션 과제와 지시문 | 실행 기록을 바탕으로 고친 그래프와 별도 평가 점수 |
| ARISE Harness | 벤치마크 과제 이름 | 카메라와 로봇 자체 상태를 읽는 프로그램과 별도 장면의 성공률 |
| Agentic Data Curation | 과제와 시뮬레이터 내부 상태를 읽는 코드 | 정리한 시연 데이터와 학습한 policy |
| VABAR | 평가할 과제와 풀이 프로그램 | 고정된 조건에서 측정한 성공률과 작업 시간 |

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

README의 Code generation 절에서 두 팔은 주사기 다섯 개를 수거함으로 옮긴다. 그래프는 한 개를 내려놓을 때마다 다음 대상을 고르는 단계로 복귀한다. 중간에 실패해도 복구 단계를 거쳐 다시 고른다. 따라서 선택 단계에 도달했다는 사실만으로 직전 시도의 성공을 판정할 수 없다.

`AGENTS.md`의 How they fit together 절은 그래프를 `workflow.json`이 든 폴더로 설명한다. 그래프 형식을 공유해도 프로젝트마다 의존하는 코드 버전이 다르다. `docs/setup.md`의 1절부터 3절까지는 필요한 Git 서브모듈만 받고 각 폴더에서 Python 환경을 구성하도록 안내한다.

| 예제와 근거 | 확인할 내용 |
|---|---|
| `video-to-simulation/SKILL.md` | CPU에서 기본 예제를 실행할 수 있다. 영상을 재현할 때는 카메라 구도, 손가락 접촉에 따른 물체 이동, 작업 절차까지 확인한다. |
| `task-to-policy-graph/SKILL.md` | `--validate-only`는 그래프를 실행하지 않고 검사한다. 시뮬레이션에서의 성공 여부는 별도로 확인한다. |
| `vabar-benchmark/SKILL.md` | 렌치 걸기의 `routine`은 미리 작성한 풀이를 실행한다. 그래프 평가에는 스킬 버전과 평가 조건을 함께 기록한다. |

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

- README 첫머리에서 실제 양팔 로봇이 카드 50장을 연속으로 쌓는 동안 48회 성공했다. 성공률은 96%이며 한 주기는 15초다. 시간당 240장은 주기로 환산한 값이다.
- Self-improvement 절의 비교는 MimicGen 4개 과제와 VABAR 3개 과제를 대상으로 한다. 처음부터 인식 결과를 쓰는 조건과 시뮬레이터 내부 상태로 시작해 인식 결과로 전환하는 조건을 비교한다.
- Overview의 대체 텍스트는 ARISE가 policy 36개 버전을 거치며 성공률을 24.7%에서 95.0%로 높였다고 설명한다. 별도 연습 예시는 MimicGen Square다.
- Data curation 절에서 MimicGen Coffee의 초기 모델은 캡슐이 걸려 뚜껑을 닫지 못한다. 개선한 모델은 캡슐을 삽입하고 뚜껑을 닫는다.
- Benchmarking 절과 벤치마크 안내서에 따르면 VABAR에는 과제 유형 6개에 난이도가 각각 2개씩 있다. 조합마다 초기 조건 30개를 고정한다.

## 5. 한계와 향후 과제 (Limitations and Future Work)

README에 소개한 그리퍼 공동 설계 연구 AGCCD는 코드가 비공개다. GaP1.5, Agentic WAM, RPG에도 설치 폴더가 없다. 공개 모듈도 베타 버전이라 인터페이스가 바뀔 수 있다.

README는 Linux x86-64와 aarch64를 열거하지만 설치 안내서는 x86-64를 기준으로 한다. GPU와 계정 요건은 모듈마다 다르다. 실제 로봇 구동은 시뮬레이션 시험과 해당 실행에 대한 사용자 확인을 거친다.

## 6. 관련 연구 (Related Work)

[[physical-ai/xie-2026-agentic-robotics|Agentic Robotics]]는 코드 수정과 데이터 개선을 개별 연구 사례로 설명한다. README의 Citation 절은 사용한 모듈의 논문을 인용하도록 안내한다. ARISE Harness와 open-robot-skills에는 독립 논문이 없다.

## 7. 용어집 (Glossary)

| 용어 | 뜻 |
|---|---|
| policy graph | 로봇 스킬과 실행 순서, 실패 시 이동할 단계를 지정한 그래프 |
| privileged code | 시뮬레이터 내부 상태를 직접 읽어 과제를 푸는 코드 |
| routine | VABAR에서 과제별로 제공하는 스크립트 풀이 |
| cell | VABAR의 과제 유형 하나와 난이도 하나를 조합한 평가 단위 |

## 8. 그림 후보 (Figure Candidates)

README의 대체 텍스트와 설명을 바탕으로 기록했다. 이미지와 영상은 내려받지 않았다.

| id | 원문 위치 | caption | strategy | 추천 |
|---|---|---|---|---|
| fig01 | Card stacking | 양팔 작업대에서 카드를 연속으로 쌓은 시연 | manual | 보류 |
| fig02 | Overview | 시뮬레이션 구성부터 벤치마크까지 여섯 가지 활용 분야 | manual | 보류 |
| fig03 | Real-to-sim | 사람의 카드 쌓기 시연과 시뮬레이션, 실제 로봇의 실행 | manual | 보류 |
| fig04 | Syringe packing | 두 팔로 수거함을 잡고 주사기를 옮기는 과정 | manual | 보류 |
| fig05 | Policy graph | 주사기 선택으로 복귀하는 정상 경로와 실패 복구 경로 | manual | ★ 반복과 복구 |
| fig06 | Self-learning | 일곱 과제의 반복별 평가 성공률과 단계별 점수 | manual | 보류 |
| fig07 | ARISE Harness | 사각 너트를 핀에 끼우는 연습과 성공률 변화 | manual | 보류 |
| fig08 | Agentic Data Curation | 시연 데이터 정리 전후의 커피 캡슐 삽입과 뚜껑 닫기 | manual | 보류 |
| fig09 | Agentic Gripper Design | 수조 바닥의 물체를 꺼내는 그리퍼와 제어 코드의 공동 설계 | manual | 보류 |
| fig10 | VABAR | 공구 걸기를 포함한 여섯 가지 평가 과제 | manual | ★ 벤치마크 구성 |
