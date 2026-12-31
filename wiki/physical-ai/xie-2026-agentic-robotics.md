---
title: "Agentic Robotics"
type: article
year: 2026
category: physical-ai
raw_path: /Users/kmyu/Desktop/project/ai-wiki/raw/articles/xie-2026-agentic-robotics.md
raw_filename: "xie-2026-agentic-robotics.md"
source_collection: external
source: xie-2026-agentic-robotics.md
author: "Shuangyu Xie, Kaiyuan Chen, Uksang Yoo, Xinyue Zhu, Ken Goldberg"
url: "https://berkeleyautomation.github.io/agentic-robotics/"
publisher: "UC Berkeley AUTOLab, NVIDIA"
tags: [physical-ai, robot-learning, manipulation, sim2real]
figures:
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
---

## 요약

사람이 공구를 하나씩 집어 정리함에 분류하는 영상을 로봇 개발에 쓰려 한다. 영상 속 손은 드라이버를 손가락으로 집지만 작업을 이어받을 로봇은 양팔 끝에 그리퍼가 달려 있다. 그리퍼는 물체를 집거나 놓을 때 쓰는 로봇의 집게다. 사람과 로봇은 같은 공구를 같은 칸에 옮겨야 해도 잡는 방법과 이동 경로가 다를 수 있다.

[Agentic Robotics](https://berkeleyautomation.github.io/agentic-robotics/)에서 영상의 첫 용도는 **로봇이 연습할 환경을 만드는 것**이다. 에이전트는 영상 속 작업대를 시뮬레이션에 재현하고, 그 안에서 로봇이 공구를 옮기는 프로그램을 작성하고 시험한다. 실제 로봇은 완성된 ROS 2 코드를 실행한다. 공구를 집을 때마다 코딩 에이전트의 답을 기다릴 필요가 없다.

![[assets/xie-2026-agentic-robotics/fig03.png]]
*AUTOLab의 도입 영상 4.8초 지점. 왼쪽부터 Franka의 공구 분류, YAM의 도구 뒤집기, UR5e의 글자 배열, ABB YuMi의 케이블 풀기를 시뮬레이션으로 보여 준다.*

[도입 영상](https://berkeleyautomation.github.io/agentic-robotics/assets/hero.mp4)에 등장하는 네 작업은 로봇의 종류도 다르고 성공의 기준도 다르다. 이 가운데 공구 분류는 시연에서 코드로 이어지는 과정을, 도구 뒤집기는 코드를 고칠 때 성능이 어떻게 바뀌는지를 보여 준다. 오른쪽 끝의 [케이블 풀기](https://sites.google.com/view/sgtm2)는 아래 벤치마크에서 다루는 케이블 삽입 및 배선과 구별된다.

## 로봇 제어 프로그램을 만드는 세 가지 방법

policy는 로봇이 현재 입력을 바탕으로 다음 동작을 정하는 규칙이다. 공구의 위치를 보고 어디를 잡을지 결정하는 규칙을 사람이 코드로 작성할 수도 있고, 사람이 공구를 옮기는 시연 데이터(demonstration)로 모델을 학습시킬 수도 있다.

UC Berkeley AUTOLab과 NVIDIA 연구진은 세 번째 방법으로 여러 에이전트가 제어 프로그램을 작성하고 반복 시험하는 개발 절차를 제안한다. 원문 표 1은 각 접근법의 장점과 비용을 다음과 같이 설명한다.

| 접근법 | 공구 분류에 적용한 예 | 연구진이 강조한 장점과 제약 |
|---|---|---|
| Model-based | 엔지니어가 로봇과 작업 환경을 모델링하고 집어서 옮기는 절차를 조정한다 | 실행이 빠르고 동작 원인을 추적하기 쉽다. 과제가 바뀔 때마다 설계와 조정에 사람이 투입된다 |
| Model-free | 로봇이 공구를 옮긴 기록으로 ACT나 VLA 같은 모델을 학습한다 | 다양한 상황에 적응할 가능성이 있다. 저자들은 산업 현장에서 요구하는 신뢰성 확보를 과제로 본다 |
| Agentic Robotics | 에이전트가 여러 조건에서 코드를 시험하고 반복해서 실패하는 부분을 고친다 | 범용 모델의 문제 해결 능력과 실행 코드의 신뢰성을 함께 얻는 것이 목표다. 표에는 비용 추정치가 없다 |

이 구분에서 중요한 점은 학습한 모델을 어디에 쓰느냐다. VLA는 시각 정보와 언어를 받아 로봇의 제어 명령을 내는 모델이다. 에이전트가 만든 프로그램도 특정 동작을 수행하는 모듈로 VLA를 호출할 수 있다.

원문 첫 화면은 소개된 과제의 policy 코드를 사람이 한 줄도 작성하지 않았다고 밝힌다. 다만 개발을 시작할 때에는 작업 목표, 로봇과 센서의 사양, 시험할 조건이 필요하다. 사람이 제공한 정보와 에이전트가 작성한 코드의 범위를 구분해야 한다.

## 시연 영상에서 실행 코드까지

![[assets/xie-2026-agentic-robotics/fig02.png]]
*원문 그림 2. 실선은 영상과 상태 정보, 코드가 이동하는 경로다. 파란 점선은 시험 결과에 따라 환경이나 코드를 수정하는 경로이며, 빨간 선은 코딩 에이전트가 관여하는 범위의 끝이다.*

[원문 그림 2](https://berkeleyautomation.github.io/agentic-robotics/#fig2)의 왼쪽 사진은 Siemens의 공구 분류 영상에서 가져왔다. 오른쪽 5번은 실제 로봇을 시험하는 단계를 표시하지만 그 안에 실린 사진은 같은 작업을 하는 YAM 로봇 두 대의 **시뮬레이션 화면**이다. 원문 캡션이 밝힌 이 차이는 그림을 실제 배포 성과로 해석할 때 중요하다.

| 단계 | 출발점 | 다음 단계로 넘기는 것 |
|---|---|---|
| Real2Sim | 짧은 영상 한 편과 목표 장비의 사양 | 작업 조건을 바꿀 수 있는 Newton 시뮬레이션 |
| 코드 생성 | 시뮬레이션과 과제별 변화 범위 | 로봇과 센서에 맞춘 실행 그래프와 ROS 2 코드 |
| Sim2Real | 실제 장비에서 실행한 코드 | 조건별 성공률과 작업 시간, 실패 영상에 따라 수정한 코드 |

### 실제 작업을 재현하는 과정

Real2Sim은 실제로 촬영한 작업을 시뮬레이션에서 재현하는 과정이다. 2026년 11월 기준 설명에서는 사람이나 로봇이 작업하는 짧은 영상을 Astra 같은 에이전트에 제공한다. 영상에 보이지 않거나 영상만으로 정하기 어려운 조건도 함께 전달한다.

- 작업 설명에는 로봇이 달성해야 할 결과를 적는다.
- 장비 사양에는 목표 로봇과 카메라 등 센서 정보를 담는다. 그림의 URDF는 사용할 로봇의 구조를 기술한 파일이다.
- 환경 정보에는 확보할 수 있는 물체의 형상과 재질, 작업 공간의 규격이 포함된다.

에이전트는 물리 엔진 Newton에서 작업을 재구성하고 실제 영상과 시뮬레이션에서 물체가 움직이는 모습을 비교한다. 이렇게 결과를 보고 물리 모델을 거꾸로 추정하는 과정을 원문에서는 Agentic Inverse Physics라고 부른다. 그림 왼쪽 아래 1B에서 차이를 찾으면 2번으로 돌아가 환경을 고친다.

RoboSimStudio는 사람과 코딩 에이전트가 이 작업을 수행하는 데 쓰는 도구다. 원문 표 2는 이 단계의 도구로 RoboSimStudio와 Newton 외에 SuperDex도 열거하지만 각 도구의 세부 역할을 모두 설명하지는 않는다.

![[assets/xie-2026-agentic-robotics/fig04.png]]
*RoboSimStudio 영상 5.88초 지점. 한쪽 끝이 바닥에 놓인 케이블을 로봇이 들어 올리자 세 가이드 위로 케이블이 휘어 있다.*

예를 들어 위 장면을 재현한다면 가이드 세 개의 위치를 맞춘 뒤 케이블 끝을 들었을 때 중간 부분이 어디까지 처지는지도 살펴볼 수 있다. 배경과 로봇이 닮아도 케이블이 다르게 휘면 가이드에 닿는 위치가 달라진다. 원문은 이처럼 영상을 대조하는 원리를 설명하며, 케이블의 일치 여부를 판정할 수치 기준은 제시하지 않는다.

### 한 번의 시연과 여러 시험 조건

공구 분류 영상 한 편은 한 가지 배치를 보여 준다. 같은 작업을 다음 날에도 수행하려면 공구가 놓인 위치나 방향이 달라질 때 어디까지 처리해야 하는지 정해야 한다. 연구진은 이처럼 예상한 범위에서 조건이 바뀌는 작업을 Variational Automation이라고 부른다.

그림 1A의 변화 범위는 시뮬레이터에 별도로 전달된다. 1B에서 실제 영상과 닮은 환경을 만드는 작업과 1A에서 시험 조건을 다양하게 만드는 작업은 목적이 다르다.

| 그림 1A의 항목 | 공구 분류에서 바꿔 볼 수 있는 조건의 예 |
|---|---|
| 위치와 방향 | 드라이버의 손잡이가 반대 방향을 향한다 |
| 물체 | 분류해야 할 공구의 구성이 달라진다 |
| 환경 | 정리함과 작업대의 배치가 바뀐다 |
| 조명 | 공구나 칸막이에 드리우는 그림자가 달라진다 |

이 표의 예는 변화 범위의 의미를 설명하기 위한 것이다. 실제 벤치마크인 VABAR는 산업, 의료, 기반 시설 분야에서 뽑은 조작 과제 6종에 표준화한 변화 조건과 두 단계의 난이도를 제공한다. Newton에서 실행하며 스킬 33개를 쓸 수 있다.

![[assets/xie-2026-agentic-robotics/fig05.png]]
*VABAR의 여섯 영상에서 각각 4.4초 지점을 캡처했다. 왼쪽 위부터 오른쪽 아래까지의 순서는 아래 표와 같다.*

| 화면 위치 | 과제별 원본 영상 | 장면에서 확인할 작업 목표 |
|---|---|---|
| 위 왼쪽 | [공구 분류](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/vabar_tool-sorting.mp4) | 상자에 섞여 있는 물체를 정리함의 칸으로 옮긴다 |
| 위 가운데 | [공구 걸기](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/vabar_tool-hanging.mp4) | 벽면의 걸이에 공구를 건다 |
| 위 오른쪽 | [기어 맞물리기](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/vabar_gear-meshing.mp4) | 기어가 서로 맞물리도록 배치한다 |
| 아래 왼쪽 | [주사기 포장](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/vabar_syringe-packing.mp4) | 주사기를 집어 용기에 담는다 |
| 아래 가운데 | [케이블 삽입](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/vabar_cable-insertion.mp4) | 케이블 끝을 연결부에 맞춘다 |
| 아래 오른쪽 | [케이블 배선](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/vabar_cable-routing.mp4) | 케이블을 작업대에 지정된 경로로 통과시킨다 |

### 스킬을 연결하고 실패에 따라 수정하는 과정

Graph-as-Policy(GaP)는 개별 동작을 수행하는 스킬과 그 실행 순서를 그래프로 표현한다. 스킬은 물체를 인식하거나 잡을 위치를 고르는 것처럼 한 가지 역할을 수행하는 모듈이다. 그래프에는 어떤 조건에서 다음 모듈로 넘어가고 어느 지점에서 다시 시도할지도 담긴다.

![[assets/xie-2026-agentic-robotics/fig06.png]]
*GaP 영상 5.76초 지점. 맨 위의 녹색 경로는 다음 물체를 처리하는 반복이고, 빨간 경로는 잡기에 실패한 뒤 다시 시도하는 반복이다.*

위 그래프에서 물체를 성공적으로 옮긴 뒤 바구니 밖에 다른 물체가 남아 있으면 다음 물체를 찾는다. 물체를 집지 못했다면 같은 물체를 다시 인식한다. 두 경로 모두 이전 단계로 이어지지만 한쪽은 정상적인 반복이고 다른 한쪽은 실패 복구다.

이 경로를 실행하는 로봇과 경로 자체를 고치는 코딩 에이전트는 서로 다른 일을 한다. 에이전트가 프로그램을 실행하고 결과를 검사하는 개발 환경을 harness라고 한다. 그림 2의 3번과 4번 사이에서는 다음 과정이 반복된다.

1. 코딩 에이전트가 인식과 잡을 위치 선택, 운동 계획, 힘 제어, 실패 복구를 담당하는 모듈을 연결한다.
2. Newton에서 조건을 바꾸며 같은 버전을 여러 번 실행한다. 시뮬레이션에서는 수천 번의 시험을 병렬로 진행할 수 있다.
3. 에이전트가 실패를 유형별로 모아 어떤 스킬이나 연결 코드를 고칠지 결정한다.
4. 수정한 버전을 다시 시험한다. 평가 목표는 주어진 변화 범위에서 성공률을 높이고 작업 한 번에 걸리는 시간을 줄이는 것이다.

이 과정을 Recursive Self-Improvement라고 부른다. 예를 들어 로봇이 공구를 놓친 직후 기존 코드에 따라 다시 집는 것은 한 번의 실행 안에서 일어난다. 여러 번 실행한 기록을 보고 에이전트가 잡을 위치를 선택하는 코드를 수정하면 다음 버전부터 그 변화가 적용된다.

### 실제 실패 영상이 돌아가는 두 경로

Sim2Real은 시뮬레이션에서 시험한 프로그램을 실제 장비로 옮기는 단계다. 개발 중에 쓰던 그래프를 대상 센서와 로봇에 맞는 ROS 2 코드로 내보낸다. 이후 실제 장비에서 조건을 바꿔 가며 성공률과 작업 시간을 측정한다.

그림 2 위쪽의 7번에서 파란 점선은 두 곳으로 이어진다. 같은 공구를 떨어뜨린 사례라도 확인해야 할 대상이 달라질 수 있다.

| 실패 영상을 검토하는 예 | 돌아갈 곳 | 다음에 검토할 내용 |
|---|---|---|
| 같은 방식으로 공구를 집었을 때 실제로만 미끄러진다 | 2번 환경 재구성 | 시뮬레이션이 실제 접촉과 물체 움직임을 재현하는지 확인한다 |
| 시뮬레이션에서도 특정 방향의 공구를 계속 놓친다 | 4번 코드 생성 | 잡을 위치를 정하는 스킬이나 재시도 경로를 검토한다 |

두 사례는 점선의 의미를 설명하기 위한 가정이다. 원문에는 영상만으로 원인을 판별해 수정 경로를 자동으로 선택하는 규칙이 없다. 실제 실행 단계에 코딩 에이전트가 없어도 실패 영상을 개발 과정에 다시 활용할 수 있다는 점이 이 구조의 핵심이다.

## 실험 결과를 읽는 방법

### 도구 24개를 뒤집는 과제

Flip Anything에서 양팔 로봇은 도구의 앞면이 아래를 향하도록 뒤집는다. 코딩 에이전트는 한 버전을 시뮬레이션에서 360회 시험하고 실패 장면을 분석해 다음 버전을 작성했다. 영상의 작은 칸 하나가 도구 한 개에 해당하며, 칸마다 오른쪽 위에 15회 중 성공한 횟수가 표시된다.

![[assets/xie-2026-agentic-robotics/fig10.png]]
*Flip Anything 영상 0.2초 지점의 첫 버전. 오른쪽 위에는 성공률 90% 이상을 기록한 도구가 24개 중 0개라고 표시된다.*

![[assets/xie-2026-agentic-robotics/fig11.png]]
*같은 영상 9.8초 지점의 36번째 버전. 오른쪽 위의 집계는 24개 중 22개이며, 칸마다 성공 횟수에는 차이가 있다.*

| 지표 | 첫 버전 | 36번째 버전 | 확인 위치 |
|---|---|---|---|
| 도구 24개를 대상으로 보고한 성공률 | 24.7% | 95.0% | 원문 4.5절의 프로젝트 설명 |
| 성공률 90% 이상인 도구 수 | 0개 | 22개 | 영상 상단의 버전별 집계 |

본문에 보고된 성공률은 70.3%p 올랐다. 영상의 두 번째 지표는 기준을 충족한 도구의 종류를 센다. 예를 들어 한 도구에서 15회 중 13회를 성공하면 그 도구의 성공률은 약 86.7%다. 13번의 성공은 전체 성공 횟수에 기여하지만 해당 도구는 90% 이상인 도구 수에 포함되지 않는다.

따라서 최종 성공률 95.0%만 보고 모든 도구에서 비슷한 성과를 냈다고 해석할 수 없다. 이 수치는 시뮬레이션에서 코드를 개선한 사례에 관한 보고다. 프로젝트 페이지는 같은 조건으로 실제 로봇을 시험한 별도 성공률을 제시하지 않는다.

### 글자 일곱 개를 밀어 배열하는 과제

Push-Alphabet의 목표는 작업대 위에 흩어진 블록을 밀어 AUTOLAB이라는 단어를 만드는 것이다. UR5e 두 대가 블록을 움직이며, 어떤 글자를 어디로 밀지 계획하는 일은 GaP 그래프 안의 MPC 스킬이 담당한다. MPC는 후보 동작의 결과를 미리 예측하고 현재 실행할 동작을 정한 뒤 새 상태에 맞춰 다시 계획하는 제어 방식이다.

![[assets/xie-2026-agentic-robotics/fig12.png]]
*Push-Alphabet 영상 1.44초 지점. 초록색 글자는 목표 위치이고 파란색과 노란색 블록은 실제로 밀어야 할 대상이다.*

![[assets/xie-2026-agentic-robotics/fig13.png]]
*같은 영상 11.28초 지점. 왼쪽 위에서 내려다본 화면과 큰 화면 모두 일곱 글자가 목표 순서에 가까워진 모습을 보여 준다.*

두 장면에서 초록색 목표 위치는 그대로이고 블록의 위치와 방향이 바뀐다. 앞의 공구 분류가 물체를 집어 옮기는 과정이라면 여기서는 여러 물체를 함께 고려하는 계획 모듈이 필요하다. 원문은 이 스킬을 그래프 안에서 어떻게 활용했는지 소개하며, 반복 시험의 성공률이나 소요 시간은 밝히지 않는다.

### 코드를 고치는 데 영향을 주는 조건

코딩 에이전트가 처음부터 좋은 코드를 쓰는 능력과 실패를 보고 다음 버전을 개선하는 능력은 따로 평가할 수 있다. 원문 4.2절의 통제 실험은 VABAR와 MimicGen의 조작 과제 9개에서 631개 설정을 비교했다. 2만 8천 회는 코딩 에이전트의 실행 횟수로, 실제 로봇의 작업 횟수와 구별된다.

![[assets/xie-2026-agentic-robotics/fig07.jpg]]
*통제 실험 개요. 위쪽 네 상자가 바꿔 본 조건이다. 가운데는 코드를 수정하는 과정이고 오른쪽 곡선은 처음 성능과 개선 폭, 수렴 후 성능을 구별하는 방법을 보여 준다.*

| 실험에서 바꾼 조건 | 비교한 내용 |
|---|---|
| 모델 | 코드를 작성하는 모델의 능력 |
| 미리 제공한 스킬 정보 | 도구만 제공하는 경우와 문서 또는 소스 코드까지 제공하는 경우 |
| 과제 피드백 | 시간에 따라 얼마나 세밀하게 정보를 제공하는지, 공간 정보를 어떻게 표현하는지 |
| 학습 순서 | 과제를 제시하는 순서와 난이도 변경이 성능 수렴에 미치는 영향 |

오른쪽 그래프에서 가로축은 수정 회차, 세로축은 과제 성공률이다. 첫 점은 코드를 처음 생성했을 때의 성능이고, 그 뒤 곡선이 올라간 만큼이 반복 수정으로 얻은 개선 폭이다. 이 그림은 평가 개념을 설명하므로 곡선의 높이로 특정 모델의 실측 성공률을 추정할 수 없다.

연구진은 에이전트가 이미 확보한 정보를 적절한 코드 수정으로 연결하는 과정에서 자주 어려움을 겪었다고 보고한다. 예를 들어 공구를 놓친 시점을 아는 것과 잡을 위치를 고치는 일은 서로 다른 문제다. 원문 요약만으로 네 조건의 효과에 순위를 매길 수는 없다.

## 학습 데이터와 그리퍼까지 바꾸는 연구

### 시연을 생성하는 코드의 개선

Agentic Data Curation에서는 에이전트가 시연 데이터를 생성하는 코드를 작성하고, 그 데이터로 policy를 학습시킨다. 학습한 결과를 시험해 실패를 찾으면 시연을 생성한 코드와 데이터 구성, 학습 방법을 함께 고친다.

처음에 살펴본 공구 분류에서는 실제 영상 한 편이 환경을 재구성할 단서였다. 이 연구에서는 시뮬레이션에서 생성한 여러 시연이 모델을 학습시키는 자료가 된다. 같은 프로젝트 페이지에서 시연을 요구하지 않는다는 설명과 시연으로 학습한다는 설명이 함께 나오는 이유다.

![[assets/xie-2026-agentic-robotics/fig08.png]]
*커피 캡슐 과제의 비교 영상 12.88초 지점. 화면 하단은 왼쪽의 실패 원인과 오른쪽의 성공 조건을 설명한다.*

캡슐이 기울어진 채 걸리면 뚜껑이 닫히지 않는다. 따라서 이 과제에서는 캡슐을 기계까지 옮긴 뒤 뚜껑을 닫을 수 있는지도 확인해야 한다. 영상에 적힌 성공률은 이 과제에서 42.5%에서 98.5%로 올랐다. 원문 4.3절이 보고한 **98.0%는 단일 과제 11개의 평균**이다.

### 물체를 잡는 기구와 코드의 공동 설계

AGCCD는 실패 원인을 추적해 그리퍼의 기계 구조와 이를 움직이는 제어 코드를 함께 수정한다. 예를 들어 손가락이 물체에 원하는 방식으로 닿지 않는 경우에는 접근 경로와 손가락 형상을 모두 검토할 수 있다.

![[assets/xie-2026-agentic-robotics/fig09.png]]
*AGCCD 영상 11.56초 지점. 로봇 팔 끝의 그리퍼와 물체가 맞닿는 부분이 보인다. 원본 영상은 이 구간을 3배속으로 표시한다.*

연구진은 예비 시뮬레이션에서 여섯 과제를 모두 수행했다고 밝혔다. 여섯이라는 수는 수행한 과제의 종류를 세며, 각 과제를 몇 번 시도했는지와 반복 성공률은 공개 페이지에 없다. VABAR의 과제 수도 여섯이지만 두 목록이 같다는 설명은 없다.

## 한계

- **물리 모델의 오차**가 남아 있다. 시뮬레이션에서 성공해도 실제 장비에서 속도와 안정성을 다시 확인해야 한다.
- **시험 비용**은 어떤 사례를 다음에 시험하고 난이도를 어떤 순서로 높이느냐에 따라 달라질 수 있다. 연구진은 이 과정을 효율화하는 일을 과제로 꼽는다.
- **수정에 걸리는 시간**은 적응 범위를 제한한다. 코딩 에이전트를 실행 경로에서 분리해도 현장에서 예기치 않은 상황에 맞춰 즉시 코드를 고칠 수 있다는 보장은 없다.
- **안전성과 적용 범위**는 추가 검증이 필요하다. 정해진 범위의 조작 과제에서 얻은 결과가 목표를 미리 한정하기 어려운 범용 로봇이나 사람과 비슷한 몸 구조의 humanoid에도 적용되는지는 확인되지 않았다.

## 핵심 용어

| 용어 | 뜻 |
|---|---|
| Variational Automation | 미리 정한 범위에서 조건이 달라져도 같은 작업 목표를 달성하도록 하는 자동화 |
| Agentic Inverse Physics | 실제 영상과 시뮬레이션 결과를 대조해 에이전트가 물리 모델을 수정하는 과정 |
| RoboSimStudio (RSS) | 사람이나 에이전트가 Newton에서 실제 작업을 재현하도록 돕는 도구 |
| Graph-as-Policy (GaP) | 스킬과 실행 경로를 그래프로 표현해 에이전트가 수정하고 시험하는 방식 |
| Recursive Self-Improvement (RSI) | 이전 버전의 실행 결과를 근거로 코드를 고치고 다시 평가하는 반복 과정 |
| VABAR | 여섯 종류의 작업에 변화 조건과 두 단계의 난이도를 정한 벤치마크 |

## 원문과 관련 자료

[UC Berkeley AUTOLab](https://autolab.berkeley.edu/)과 NVIDIA가 작성한 [프로젝트 원문](https://berkeleyautomation.github.io/agentic-robotics/)은 2026년 11월 기준의 절차를 설명한다. 12월 17일 공지에 연결된 [Berkeley Agentic Robotics Toolkit (BART)](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit)은 공개 코드를 한곳에서 찾는 출발점이다.

### 연구별 논문과 구현

아래 링크는 원문이 소개한 자료다. 공구 분류 과정을 따라가려면 환경을 만드는 RoboSimStudio, 시험 조건을 정하는 VABAR, 코드를 만드는 GaP 순서로 볼 수 있다.

| 주제와 프로젝트 | 논문과 설명 | 구현과 시연 |
|---|---|---|
| 환경 재구성 [RoboSimStudio](https://robosimstudio.github.io) | [논문](https://arxiv.org/abs/2610.18835) / [PDF](https://robosimstudio.github.io/robosimstudio.pdf) | [코드](https://github.com/robosimstudio/robosimstudio) / [영상](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/rss.mp4) |
| 조작 벤치마크 [VABAR](https://berkeleyautomation.github.io/vabar-website/) | 위의 과제별 영상 6편 | [코드](https://github.com/BerkeleyAutomation/VABAR) |
| 그래프 생성 [GaP](https://graph-robots.github.io/gap/) | [CoRL 2026 논문](https://arxiv.org/abs/2607.05369) / [개발 문서](https://graph-robots.github.io/graph-as-policy/) | [코드](https://github.com/graph-robots/graph-as-policy) / [스킬 모음](https://github.com/graph-robots/open-robot-skills) / [영상](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/gap.mp4) |
| [코드 수정 통제 실험](https://graph-robots.github.io/agentic-self-learning/) | [논문](https://arxiv.org/abs/2611.09030) / [평가 도식](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/study.jpg) | [코드](https://github.com/graph-robots/agentic-self-learning) |
| [Agentic Data Curation](https://yolandaxzhu.com/agentic-data-curation/) | [논문](https://arxiv.org/abs/2612.06252) | [코드](https://github.com/YolandaXZhu/agentic-data-curation) / [영상](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/adc.mp4) |
| 그리퍼 설계 [AGCCD](https://agentic-design.github.io/) | [논문 PDF](https://agentic-design.github.io/assets/paper/agccd.pdf) | [영상](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/agccd.mp4) |
| 도구 뒤집기 [Flip Anything](https://berkeleyautomation.github.io/flipanything) | CoRL 2026 Late-Breaking Result | [버전별 비교 영상](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/flip.mp4) |
| 글자 배열 Push-Alphabet | [Push-T 논문](https://arxiv.org/abs/2608.18227) / [HTML 본문](https://arxiv.org/html/2608.18227v1) | [시뮬레이션 영상](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/push.mp4) |

### 배경 자료와 보도

- 로봇 데이터 수집 문제를 다룬 [Science Robotics 사설](https://bit.ly/Robot-Data-Gap)은 2025년 8월에 나왔다.
- Ken Goldberg는 [2026년 6월 ICRA 기조강연](https://bit.ly/Agentic-Robotics-plenary-by-Ken-Goldberg)과 [9월 에세이](https://x.com/Ken_Goldberg/status/2100986412762087909)에서 두 제어 접근법을 연결하는 관점을 소개했다.
- 산업 현장의 사례는 [Ambi Robotics의 2026년 9월 글](https://www.ambirobotics.com/blog/agentic-robotics/)에 연결된다.
- 원문이 수록한 보도는 2026년 11월 9일자 [IEEE Spectrum](https://spectrum.ieee.org/agentic-robotics)과 [UC Berkeley News](https://news.berkeley.edu/2026/11/09/recent-advances-in-ai-are-creating-a-paradigm-shift-for-robotics/), 12월 17일자 [The New York Times](https://www.nytimes.com/2026/12/17/science/intelligent-robots-ai.html)다.

## 관련 페이지

- [[physical-ai/berkeleyautomation-berkeley-agentic-robotics-toolkit|Berkeley Agentic Robotics Toolkit (BART)]]에서 모듈별 설치 조건과 렌치 걸기 실행, 장보기 물품을 담는 그래프 생성 예제를 확인할 수 있다.
- [[physical-ai/zhao-2023-learning-fine-grained-bimanual-manipulation|ALOHA와 ACT]]에서 양팔 로봇의 시연 데이터를 모델 학습에 직접 쓰는 과정을 비교할 수 있다.
- [[physical-ai/lu-2026-aspire-agentic-skills-discovery-for|ASPIRE]]는 코딩 에이전트가 검증한 수정을 모아 다음 과제에서도 재사용하는 방법을 다룬다.
- [[physical-ai/li-2026-harness2-building-robotic-harnesses-with|Harness²]]는 시뮬레이션에서 만든 스킬을 실제 실행 중에 VLM이 선택한다. 배포 뒤 모델이 담당하는 역할을 비교하기 좋다.
- [[physical-ai/torayeff-robogym|robogym]]은 에이전트가 다음 명령을 계산하는 동안에도 시뮬레이션 시간이 흐른다. 개발과 실행을 분리하는 이유를 이해할 수 있는 사례다.
