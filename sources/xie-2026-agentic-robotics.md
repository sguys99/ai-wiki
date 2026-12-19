---
title: "Agentic Robotics"
type: article
year: 2026
category: physical-ai
raw_path: /Users/kmyu/Desktop/project/ai-wiki/raw/articles/xie-2026-agentic-robotics.md
raw_filename: "xie-2026-agentic-robotics.md"
source_collection: external
author: "Shuangyu Xie, Kaiyuan Chen, Uksang Yoo, Xinyue Zhu, Ken Goldberg"
url: "https://berkeleyautomation.github.io/agentic-robotics/"
publisher: "UC Berkeley AUTOLab, NVIDIA"
tags: [physical-ai, robot-learning, manipulation, sim2real]
figures:
  - id: fig01
    label: Figure 1
    kind: figure
    file: assets/xie-2026-agentic-robotics/fig01.jpg
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig01.jpg
    caption: "두 제어 접근법 사이에 Agentic Robotics를 배치한 원문 삽화"
    strategy: fetched
    curated: false
  - id: fig02
    label: Figure 2
    kind: figure
    file: assets/xie-2026-agentic-robotics/fig02.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig02.png
    caption: "실제 시연에서 ROS 2 코드까지의 세 단계와 실패 영상이 돌아가는 두 경로"
    strategy: crop
    curated: true
  - id: fig03
    label: AUTOLab
    kind: figure
    file: assets/xie-2026-agentic-robotics/fig03.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig03.png
    caption: "공구 분류, 도구 뒤집기, 글자 배열, 케이블 풀기를 나란히 보여 주는 시뮬레이션"
    strategy: screenshot
    curated: true
  - id: fig04
    label: RoboSimStudio
    kind: figure
    file: assets/xie-2026-agentic-robotics/fig04.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig04.png
    caption: "RoboSimStudio에서 로봇이 파란 가이드 위로 케이블을 들어 올린 장면"
    strategy: screenshot
    curated: true
  - id: fig05
    label: VABAR
    kind: figure
    file: assets/xie-2026-agentic-robotics/fig05.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig05.png
    caption: "공구 분류부터 케이블 배선까지 VABAR가 제시한 여섯 가지 조작 과제"
    strategy: crop
    curated: true
  - id: fig06
    label: GaP
    kind: figure
    file: assets/xie-2026-agentic-robotics/fig06.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig06.png
    caption: "GaP의 물체 옮기기 그래프에서 다음 물체로 넘어가는 경로와 실패 후 재시도 경로"
    strategy: screenshot
    curated: true
  - id: fig07
    label: Controlled Study
    kind: figure
    file: assets/xie-2026-agentic-robotics/fig07.jpg
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig07.jpg
    caption: "코드 수정에 영향을 주는 네 조건과 반복 횟수에 따른 성공률 평가 방법"
    strategy: fetched
    curated: true
  - id: fig08
    label: Agentic Data Curation
    kind: figure
    file: assets/xie-2026-agentic-robotics/fig08.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig08.png
    caption: "커피 캡슐이 기울어 뚜껑이 걸린 경우와 캡슐이 들어가 뚜껑이 닫힌 경우"
    strategy: screenshot
    curated: true
  - id: fig09
    label: AGCCD
    kind: figure
    file: assets/xie-2026-agentic-robotics/fig09.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig09.png
    caption: "AGCCD 시뮬레이션에서 물체를 잡은 그리퍼의 구조와 접촉 위치"
    strategy: screenshot
    curated: true
  - id: fig10
    label: Flip Anything v001
    kind: figure
    file: assets/xie-2026-agentic-robotics/fig10.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig10.png
    caption: "Flip Anything 첫 버전에서 도구 24개를 각각 15회씩 시험한 결과"
    strategy: screenshot
    curated: true
  - id: fig11
    label: Flip Anything v036
    kind: figure
    file: assets/xie-2026-agentic-robotics/fig11.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig11.png
    caption: "Flip Anything 36번째 버전에서 도구 22개가 성공률 90% 이상을 기록한 화면"
    strategy: screenshot
    curated: true
  - id: fig12
    label: Push-Alphabet start
    kind: figure
    file: assets/xie-2026-agentic-robotics/fig12.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig12.png
    caption: "Push-Alphabet의 흩어진 글자 블록 일곱 개와 초록색 목표 위치"
    strategy: screenshot
    curated: true
  - id: fig13
    label: Push-Alphabet end
    kind: figure
    file: assets/xie-2026-agentic-robotics/fig13.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig13.png
    caption: "두 로봇 팔이 블록을 밀어 AUTOLAB 순서로 배치한 시뮬레이션 장면"
    strategy: screenshot
    curated: true
  - id: fig14
    label: Full page
    kind: figure
    file: assets/xie-2026-agentic-robotics/page-full.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/page-full.png
    caption: "연구 개요와 프로젝트별 자료, 참고문헌, 보도 목록을 포함한 원문 전체 화면"
    strategy: screenshot
    curated: false
---

## 한 줄 요약 (One-line Summary)

Agentic Robotics는 짧은 시연 영상으로 로봇 작업을 시뮬레이션에 재현하고, 코딩 에이전트가 그 안에서 시험하고 고친 프로그램을 실제 로봇이 ROS 2 코드로 실행하게 한다.

## 1. 자료 정보 (Document Information)

- [Agentic Robotics](https://berkeleyautomation.github.io/agentic-robotics/)는 UC Berkeley AUTOLab과 NVIDIA가 관련 연구를 모아 설명한 프로젝트 페이지다. 저자는 Shuangyu Xie, Kaiyuan Chen, Uksang Yoo, Xinyue Zhu, Ken Goldberg다.
- 2026년 11월 기준의 개발 절차를 소개하고 12월 17일 공지에서 [Berkeley Agentic Robotics Toolkit](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit) 공개를 알렸다.
- 수치의 출처는 프로젝트 페이지 각 절과 내장 영상이다. 링크로 소개된 개별 논문의 본문은 수집 범위에 포함하지 않았다.

## 2. 주요 기여 (Key Contributions)

원문 1절과 표 1은 누가 언제 제어 프로그램을 만드는지에 따라 접근법을 나눈다. policy는 로봇이 현재 입력에 따라 다음에 할 동작을 정하는 규칙이다.

| 접근법 | 개발 방법 | 저자가 강조한 특성 |
|---|---|---|
| Model-based | 엔지니어가 과제마다 모델과 코드를 설계하고 조정한다 | 빠르고 해석하기 쉬우나 새 과제마다 공수가 든다 |
| Model-free | 실제 시연 데이터(demonstration)로 VLA나 ACT를 학습한다 | 적용 범위가 넓어질 가능성과 산업용 신뢰성 문제가 함께 있다 |
| Agentic Robotics | 여러 에이전트가 모듈을 작성하고 시험 결과에 따라 수정한다 | 범용 모델의 문제 해결 능력과 실행 코드의 신뢰성을 함께 추구한다 |

기본 절차에서 시연 한 건은 작업 환경을 재현할 근거다. 로봇이 사람의 동작을 모방하도록 학습시킬 데이터셋은 요구하지 않는다. 개별 모듈에는 이미 학습한 VLA policy를 쓸 수 있다.

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

원문 상단의 11월 설명과 3절 표 2, 그림 2를 함께 보면 실제 영상이 두 시점에 쓰인다. 처음에는 작업을 재현하는 기준이 되고, 배포 뒤에는 실제 실패를 진단할 근거가 된다.

| 단계 | 입력과 도구 | 수정 대상과 출력 |
|---|---|---|
| Real2Sim | 시연 영상, 작업 설명, 로봇과 센서 사양, 형상과 재질 정보. 표 2는 RSS, Newton, SuperDex를 열거한다 | 실제 영상과 가상 실행을 비교해 파라미터를 바꿀 수 있는 Newton 환경을 만든다 |
| 코드 생성 | 시뮬레이션, 예상 변화 범위, GaP와 스킬 모음 | 성공률을 높이고 작업 한 번에 걸리는 시간을 줄이도록 그래프와 모듈을 수정한다 |
| Sim2Real | 내보낸 ROS 2 코드, 실제 센서와 로봇 | 조건을 바꾸어 실제로 실행하고 영상과 성능을 개발 단계에 전달한다 |

그림 2의 1A는 물체의 위치와 방향, 물체 구성, 환경, 조명을 바꾸는 범위를 뜻한다. 1B에서는 실제 영상과 시뮬레이션 결과를 비교한다. 2번은 작업 환경을 재구성하며 3번 시뮬레이터와 4번 코딩 에이전트는 상태 정보와 코드를 주고받는다.

harness는 에이전트가 코드를 실행하고 결과를 확인할 수 있게 하는 환경이다. GaP는 인식, 잡을 위치 선택, 운동 계획, 힘 제어, 실패 복구를 모듈로 나누고 그래프로 연결한다. 에이전트는 실패를 유형별로 묶어 스킬과 연결 코드를 수정한다.

그림 2의 빨간 선 오른쪽에서는 에이전트 없이 코드를 실행한다. 5번에서 얻은 영상을 받아 7번에서 조건별 성공률과 작업 시간을 평가한다. 파란 점선은 실제 실패가 환경 재구성이나 코드 수정으로 이어지는 두 경로다. 원문은 경로를 자동으로 고르는 기준을 제시하지 않는다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

| 근거 | 범위 | 보고 내용 |
|---|---|---|
| 4.1절 RoboSimStudio와 VABAR | Newton 기반 환경과 벤치마크 | 공구 분류와 걸기, 기어 맞물리기, 주사기 포장, 케이블 삽입과 배선까지 6종이다. 난이도는 2단계이며 스킬 33개를 제공한다 |
| 4.2절 GaP와 통제 실험 | 시뮬레이션 9개 과제, 설정 631개, 코딩 에이전트 실행 2만 8천 회 | 모델, 스킬 사전 정보, 피드백 구조, 학습 순서를 비교했다. 주어진 정보를 올바른 코드 수정으로 연결하는 데 어려움이 있었다 |
| 4.3절 Agentic Data Curation | 단일 과제 11개 | 시연을 만드는 코드와 데이터, 학습 방법을 함께 수정해 평균 성공률 98.0%를 기록했다. 커피 캡슐 영상은 해당 과제에서 42.5%와 98.5%를 비교한다 |
| 4.4절 AGCCD | 예비 시뮬레이션 | 그리퍼 구조와 제어 코드를 함께 고쳐 6개 과제를 모두 수행했다. 시도별 성공률은 제시하지 않았다 |
| 1절과 4.5절 Flip Anything | 도구 24개, 회차당 시뮬레이션 360회, 버전 36개 | 양팔로 도구를 뒤집는 성공률이 24.7%에서 95.0%로 70.3%p 올랐다. 영상 상단의 성공률 90% 이상 도구 수는 0개에서 22개로 바뀌었다 |
| 4.5절 Push-Alphabet | UR5e 두 대와 글자 블록 7개 | GaP 안에서 여러 글자를 함께 다루는 MPC 스킬로 AUTOLAB을 배열했다 |

## 5. 한계와 향후 과제 (Limitations and Future Work)

원문 5절은 불완전한 물리 모델과 반복 실험의 효율을 과제로 남긴다. 실제 환경과 시뮬레이션 양쪽에서 속도와 안정성을 조정해야 하며 안전이 중요한 응용에는 추가 검증이 필요하다. 코드 수정에 걸리는 시간이 실시간 적응을 제한하고 범용 로봇과 humanoid로의 확장 가능성도 미확인 상태다.

## 6. 관련 연구 (Related Work)

- [RoboSimStudio](https://robosimstudio.github.io)와 [VABAR](https://berkeleyautomation.github.io/vabar-website/)는 환경 구성과 과제 평가를 각각 맡는다.
- [GaP](https://graph-robots.github.io/gap/)와 [통제 실험](https://graph-robots.github.io/agentic-self-learning/)은 코드 생성 방식과 그 효과를 평가하는 방법을 다룬다.
- [Agentic Data Curation](https://yolandaxzhu.com/agentic-data-curation/)과 [AGCCD](https://agentic-design.github.io/)는 수정 범위를 데이터와 기구 설계로 넓힌다.
- [Flip Anything](https://berkeleyautomation.github.io/flipanything)과 [Push-Alphabet](https://arxiv.org/html/2608.18227v1)은 도구 뒤집기와 글자 블록 배열 사례다.

## 7. 용어집 (Glossary)

| 용어 | 뜻 |
|---|---|
| Variational Automation | 미리 정한 범위에서 작업 조건이 달라져도 같은 목표를 달성하도록 하는 자동화 |
| Agentic Inverse Physics | 에이전트가 실제 영상과 시뮬레이션을 비교하면서 물리 모델을 수정하는 절차 |
| RoboSimStudio (RSS) | 사람과 에이전트가 Newton에서 작업 환경을 재구성하는 도구 |
| Graph-as-Policy (GaP) | 개별 스킬과 실행 경로를 그래프로 표현해 시험하고 수정하는 방식 |
| Recursive Self-Improvement (RSI) | 앞선 실행의 실패를 분석하고 코드를 수정해 다시 시험하는 과정 |
| VABAR | 작업 조건의 변화 범위와 난이도를 정한 조작 벤치마크 |

## 8. 그림 후보 (Figure Candidates)

| id | page | caption | strategy | 추천 |
|---|---|---|---|---|
| fig01 | 2절 | 두 제어 접근법 사이에 Agentic Robotics를 배치한 원문 삽화 | fetched | 원본 보관 |
| fig02 | 3절 | 실제 시연에서 ROS 2 코드까지의 세 단계와 실패 영상이 돌아가는 두 경로 | crop | ★ wiki 권장 |
| fig03 | 도입 | 공구 분류, 도구 뒤집기, 글자 배열, 케이블 풀기를 나란히 보여 주는 시뮬레이션 | screenshot | ★ wiki 권장 |
| fig04 | 4.1절 | RoboSimStudio에서 로봇이 파란 가이드 위로 케이블을 들어 올린 장면 | screenshot | ★ wiki 권장 |
| fig05 | 4.1절 | 공구 분류부터 케이블 배선까지 VABAR가 제시한 여섯 가지 조작 과제 | crop | ★ wiki 권장 |
| fig06 | 4.2절 | GaP의 물체 옮기기 그래프에서 다음 물체로 넘어가는 경로와 실패 후 재시도 경로 | screenshot | ★ wiki 권장 |
| fig07 | 4.2절 | 코드 수정에 영향을 주는 네 조건과 반복 횟수에 따른 성공률 평가 방법 | fetched | ★ wiki 권장 |
| fig08 | 4.3절 | 커피 캡슐이 기울어 뚜껑이 걸린 경우와 캡슐이 들어가 뚜껑이 닫힌 경우 | screenshot | ★ wiki 권장 |
| fig09 | 4.4절 | AGCCD 시뮬레이션에서 물체를 잡은 그리퍼의 구조와 접촉 위치 | screenshot | ★ wiki 권장 |
| fig10 | 4.5절 | Flip Anything 첫 버전에서 도구 24개를 각각 15회씩 시험한 결과 | screenshot | ★ wiki 권장 |
| fig11 | 4.5절 | Flip Anything 36번째 버전에서 도구 22개가 성공률 90% 이상을 기록한 화면 | screenshot | ★ wiki 권장 |
| fig12 | 4.5절 | Push-Alphabet의 흩어진 글자 블록 일곱 개와 초록색 목표 위치 | screenshot | ★ wiki 권장 |
| fig13 | 4.5절 | 두 로봇 팔이 블록을 밀어 AUTOLAB 순서로 배치한 시뮬레이션 장면 | screenshot | ★ wiki 권장 |
| fig14 | 전체 | 연구 개요와 프로젝트별 자료, 참고문헌, 보도 목록을 포함한 원문 전체 화면 | screenshot | 원본 보관 |
