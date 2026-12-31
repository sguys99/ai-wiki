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
source: berkeleyautomation-berkeley-agentic-robotics-toolkit.md
---

## 요약

[Berkeley Agentic Robotics Toolkit](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/README.md)은 코딩 에이전트와 함께 로봇 작업을 설계하고 시험할 때 쓰는 도구 모음이다. Berkeley AUTOLab과 협력 연구진이 독립 프로젝트 일곱 개를 한 저장소에 모았다. 약칭은 BART다.

예를 들어 로봇 팔로 렌치를 거는 작업을 준비할 때는 **무엇을 확인하려는지**에 따라 출발점이 달라진다. 시뮬레이션에서 로봇이 렌치를 거는 모습을 보려면 VABAR의 예제를 실행하면 된다. 사람이 일하는 영상 속 작업대를 재현하려면 RoboSimStudio로 시작한다. 로봇이 물건을 옮길 순서와 실패했을 때의 대응을 직접 정하려면 Graph-as-Policy를 쓴다.

## 목적에 따른 모듈 선택

policy는 로봇이 현재 상황에서 다음에 할 동작을 정하는 규칙이다. 이 규칙을 사람이 읽고 고칠 수 있는 프로그램으로 작성할 수도 있고, 성공한 작업 기록을 예로 삼아 신경망에 가르칠 수도 있다. BART에는 두 방식에 필요한 도구와 결과를 시험할 환경이 함께 있다.

| 하고 싶은 일 | 필요한 모듈 | 얻는 결과 |
|---|---|---|
| 영상 속 작업대와 물체를 재현한다 | RoboSimStudio | 물체를 움직이며 시험할 수 있는 물리 시뮬레이션 |
| 작업을 문장으로 설명하고 제어 코드를 만든다 | Graph-as-Policy와 open-robot-skills | 로봇 스킬을 순서와 조건에 따라 연결한 그래프 |
| 실패한 단계를 찾아 코드를 고친다 | agentic-self-learning과 RoboSimStudio | 수정한 그래프와 연습에 쓰지 않은 조건에서의 점수 |
| 카메라를 보고 작업하는 프로그램을 만든다 | ARISE Harness | 영상과 로봇 자체 상태로 작동하는 프로그램, 별도 장면에서의 성공률 |
| 작업 기록을 정리해 신경망을 학습한다 | Agentic Data Curation | 시연 데이터(demonstration)와 그 자료로 학습한 policy |
| 같은 조건에서 여러 풀이를 비교한다 | VABAR | 과제별 성공률과 작업 시간 |

### 주사기 다섯 개를 옮기는 그래프

[주사기 수거 예제](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/README.md#code-generation)에서 한쪽 팔은 수거함을 잡고 다른 팔은 쟁반에서 주사기를 하나씩 집어 옮긴다. 코딩 에이전트가 사람이 준 피드백을 반영해 프로그램을 고쳤고, Graph-as-Policy가 실제 로봇에서 그 프로그램을 실행했다.

작업 지시문(instruction)은 “주사기 다섯 개를 수거함으로 옮겨라”처럼 목표를 알려 주는 문장이다. 이를 실행하려면 주사기를 하나 옮긴 뒤에 무엇을 할지, 집는 도중에 실패하면 어디서 다시 시작할지도 정해야 한다. 이 순서와 분기를 기록한 것이 **policy 그래프**다. 그래프 한 개는 `workflow.json` 파일을 포함하는 폴더에 저장한다.

| 상황 | [예제 그래프](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/media/graph_as_policy_syringe_packing_graph.svg)의 흐름 |
|---|---|
| 작업을 시작한다 | `look`에서 쟁반을 살피고 `choose`에서 대상을 고른다. |
| 대상을 골랐다 | 접근해 집고 들어 올린 뒤 수거함까지 운반해 내려놓는다. |
| 한 개를 내려놓았다 | `drop`에서 `choose`로 복귀해 다음 주사기를 찾는다. |
| 중간 단계가 실패했다 | `skip_it`, `put_back`, `let_go` 중 해당 복구 단계를 거쳐 `choose`로 복귀한다. |
| 남은 주사기가 없다 | `finish`에서 작업을 마친다. |

정상 경로와 복구 경로는 모두 `choose`에 도달한다. 따라서 실행 기록에 `choose`가 다섯 번 나타나도 주사기를 다섯 개 옮겼다고 결론 내릴 수 없다. 앞선 단계가 `drop`이었는지 복구 단계였는지 살피고, 최종적으로 수거함에 들어간 주사기를 확인해야 한다. 아래 실습에서도 그래프 검사와 작업 성공을 따로 확인하는 이유다.

## 설치 준비

### 실행 환경과 비용

[설치 안내서](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/docs/setup.md)는 Linux x86-64에서 Git과 `uv`를 사용하는 절차를 설명한다. `uv`는 모듈마다 필요한 Python 버전을 받아 독립된 환경을 구성한다. README의 공통 사양은 Python 3.11 이상이며 Linux aarch64도 열거한다. 아래 명령은 설치 안내서의 x86-64 환경을 기준으로 한다.

GPU를 쓸 때는 `nvidia-smi`로 기종과 드라이버, 사용 가능한 메모리를 먼저 확인한다. README에는 NVIDIA Turing 이상과 CUDA 13을 지원하는 R580 이상 드라이버가 명시돼 있다. 로컬에 CUDA Toolkit을 따로 설치할 필요는 없다. 모듈에 따라 다음 조건이 추가된다.

| 모듈 | 환경과 준비물 | 처음 실행할 때 확인할 점 |
|---|---|---|
| RoboSimStudio | Python 3.12, 기본 예제는 CPU 지원 | 빛의 경로를 계산하는 렌더러를 제외하면 1.8 GB 다운로드를 생략한다. |
| VABAR | Python 3.12, NVIDIA GPU | 설치에 약 12 GB가 필요하다. 기본 스크립트는 API 키 없이 실행한다. |
| Graph-as-Policy | Python 3.10 이상, EGL, 메모리 24 GB 이상인 NVIDIA GPU 한 장 | 모델 가중치 약 3.5 GB, LLM 접속 권한과 SAM3 접근 권한이 필요하다. |
| agentic-self-learning | Python 3.12, NVIDIA GPU, Claude 또는 Codex | 단위 테스트는 GPU나 에이전트 없이 실행할 수 있다. |
| ARISE Harness | 벤치마크별 환경, NVIDIA GPU, Claude CLI | 프로그램 작성 전에 `--dry-run`으로 실행 계획을 확인한다. |
| Agentic Data Curation | 벤치마크별 환경, NVIDIA GPU, FFmpeg | 에이전트 스크립트를 쓰려면 코딩 에이전트 CLI도 필요하다. |

### 저장소 복제와 모듈 선택

Git 서브모듈은 다른 저장소의 특정 커밋을 가리킨다. 처음 BART를 복제하면 모듈 폴더가 비어 있을 수 있다. 다음 명령으로 저장소를 받은 뒤 `git submodule status` 출력에서 줄 맨 앞이 `-`인 항목을 찾으면 아직 받지 않은 모듈을 알 수 있다.

```bash
git clone https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit.git
cd Berkeley-Agentic-Robotics-Toolkit
git submodule status
```

각 예제는 서로 독립적이며 BART 최상위 폴더에서 시작한다. 한 모듈의 실습을 마치면 `cd ..`로 최상위 폴더에 복귀한 뒤 다음 예제를 선택한다. 문서와 같은 버전으로 실습하려면 모듈을 받기 전에 `git checkout --detach a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31`로 수집 당시 커밋을 선택한다.

최상위 폴더를 복제할 때 `--recurse-submodules`를 붙이면 VABAR 내부의 Isaac Lab Arena가 관리하는 대규모 저장소까지 받으려 한다. 일부는 SSH로만 가져와서 도중에 멈출 수 있다. 이미 여기서 멈췄다면 기존 폴더에서 필요한 모듈만 초기화하면 된다. 하위 시뮬레이터까지 받는 `--recursive` 옵션은 `graph-as-policy`에만 쓴다.

### 코딩 에이전트에 맡기는 방법

Codex나 Claude Code를 BART 최상위 폴더에서 열면 [에이전트 안내서](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/AGENTS.md)에서 목적에 맞는 모듈과 작업 절차를 찾을 수 있다. 예를 들어 첫 목표를 렌치 걸기 시연으로 정했다면 아래처럼 요청한다.

```text
VABAR의 tool_hanging/wrenches_level1을 시뮬레이션에서 보고 싶어.
먼저 이 컴퓨터의 GPU와 필요한 다운로드 용량을 확인해 줘.
설치 전에 내 확인을 받고, 기본 풀이인 routine으로 한 번 실행해 줘.
성공 판정과 녹화한 영상의 경로를 알려 줘.
```

여기서 코딩 에이전트가 읽는 스킬은 설치와 실행 절차를 설명한 문서다. 한편 `open-robot-skills`의 스킬은 그래프가 로봇을 제어할 때 쓰는 기능이다. 위 요청은 VABAR에 포함된 풀이를 지정했으므로 별도로 그래프를 생성할 필요가 없다.

## 설치와 실행 예제

### 예제 1. GPU 없이 시뮬레이터 실행하기

처음에는 RoboSimStudio의 기본 장면을 실행해 Python 환경과 시뮬레이터가 작동하는지 확인한다. GPU가 없거나 광선 추적용 RT 코어가 없다면 아래처럼 `rtx` 의존성을 제외하고 CPU 옵션을 선택한다. `UV_NO_GROUP`은 이 명령에만 적용하므로 다음 실습의 설치 환경에는 영향을 주지 않는다.

```bash
git submodule update --init robosimstudio
cd robosimstudio
UV_NO_GROUP=rtx uv run --extra cpu examples/00_getting_started/00_hello_world.py
```

첫 실행에서 `uv`가 환경을 만든다. RT 코어가 있는 NVIDIA GPU에서 기본 렌더러까지 사용하려면 마지막 줄을 `uv run examples/00_getting_started/00_hello_world.py`로 바꾼다. 기본 장면이 실행되면 설치를 확인한 것이다. 영상 속 물체가 실제처럼 움직이는지는 장면을 만든 다음에 시험한다.

[영상 재구성 안내서](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/.claude/skills/video-to-simulation/SKILL.md)에는 두 팔로 스펀지를 잡고 금속 막대를 닦는 참고 영상이 있다. 예를 들어 BART 최상위 폴더에서 코딩 에이전트에 다음과 같이 요청할 수 있다.

```text
media/robosimstudio_input_wipe_the_bar.mp4를 참고해서
RoboSimStudio에 막대를 닦는 장면을 만들어 줘.
카메라 구도와 스펀지가 움직이는 방식을 원본과 비교해 줘.
./ctl physics 결과와 재현하지 못한 부분도 알려 줘.
```

이 작업에서 `./ctl new`는 참고 영상을 복사하고 장면을 편집할 폴더를 만든다. 에이전트는 `scene.py`를 수정하면서 보정한 카메라로 본 구도를 원본과 맞춘다. 그다음 손가락이 물체에 접촉해 힘을 전달하는지, 작성한 절차가 영상의 작업을 수행하는지 확인한다. 안내서의 실시간 편집 예시는 사용 가능한 GPU를 지정한다. CPU에서 지원하는 재료의 범위는 `robosimstudio/examples/install.md`에서 확인할 수 있다.

### 예제 2. 렌치 걸기 실행과 녹화

NVIDIA GPU가 있고 제어 프로그램이 실제로 작업을 마치는 과정을 보고 싶다면 VABAR에서 시작할 수 있다. 먼저 BART 최상위 폴더에서 대소문자를 구별해 `VABAR`를 받는다. RT 코어가 없는 GPU에서는 `uv sync` 대신 `UV_NO_GROUP=rtx uv sync`를 쓴다.

```bash
git submodule update --init VABAR
cd VABAR
uv sync
uv run python -m vabar list
uv run python -m vabar run --task tool_hanging/wrenches_level1 --solve routine --record
```

`list`는 선택할 수 있는 과제를 출력한다. 마지막 명령은 공구 걸기 중 렌치의 첫 번째 난이도를 선택한다. `--solve routine`이 과제에 딸린 스크립트를 실행하고 `--record`가 실행 과정을 영상으로 남긴다. 이때 성공하면 제공된 풀이가 해당 조건에서 작동한 것이다. 코딩 에이전트가 새로 만든 프로그램의 성적은 따로 측정해야 한다.

[벤치마크 안내서](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/.claude/skills/vabar-benchmark/SKILL.md)에 따르면 VABAR는 다음 여섯 유형마다 난이도를 두 단계로 나눈다. 같은 유형과 난이도를 묶은 평가 단위를 cell이라고 한다. 각 cell에는 초기 조건이 고정된 사례가 30개씩 있다.

| 작업 유형 | 평가하는 작업 |
|---|---|
| 공구 분류 | 섞여 있는 공구를 정리함에 나눠 담는다. |
| 공구 걸기 | 렌치나 가위 같은 공구를 걸이에 건다. |
| 기어 맞물리기 | 기어가 서로 맞물리도록 배치한다. |
| 주사기 포장 | 주사기를 집어 용기에 담는다. |
| 케이블 삽입 | 케이블 끝을 연결부에 끼운다. |
| 케이블 배선 | 케이블이 지정된 경로를 지나도록 한다. |

같은 `VABAR/` 폴더에서 다음 두 명령을 실행하면 평가 단위 12개를 살펴보고 공구 걸기 1단계의 실행 계획을 확인할 수 있다. `--print`는 실행할 명령만 보여 준다.

```bash
uv run python -m vabar bench --list
uv run python -m vabar bench --cell tool_hanging/L1 --print
```

여러 사례를 평가하려면 처음 한 번 `uv run python -m vabar warmup`으로 렌더러를 컴파일한다. 안내서의 예상 시간은 5분에서 8분이다. 이후 `uv run python -m vabar bench --cell tool_hanging/L1 --config fast`는 처음 15개 사례를 사용한다. 30개 모두를 평가하려면 끝에 `--limit 30`을 추가한다. 결과에는 실제 실행한 사례 수와 평가 설정을 함께 적어야 두 실험의 성공률을 비교할 수 있다.

### 예제 3. 장보기 물품을 바구니에 담는 그래프 만들기

이번에는 코딩 에이전트에 작업 목표를 주고 프로그램을 만든다. [그래프 생성 안내서](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/.claude/skills/task-to-policy-graph/SKILL.md)의 예제는 장보기 물품을 모두 바구니에 담는 과제다. BART 최상위에서 실행 엔진과 로봇 스킬을 나란히 받으면 엔진이 `../open-robot-skills`를 자동으로 찾는다.

```bash
git submodule update --init open-robot-skills
git submodule update --init --recursive graph-as-policy
cd graph-as-policy
uv sync
```

`uv sync`에서 특정 폴더가 Python 프로젝트가 아니라는 오류가 나면 하위 시뮬레이터가 빠졌을 수 있다. BART 최상위에서 두 번째 명령을 다시 실행하고 `graph-as-policy/`에서 설치를 계속한다.

기본 모델 서비스는 `OPENROUTER_API_KEY`를 읽는다. SAM3 가중치를 받으려면 접근 승인을 받은 Hugging Face 계정의 `HF_TOKEN`도 필요하다. 두 값은 실행 환경에 전달하고 파일에 기록하지 않는다. Vertex를 쓸 경우에는 `uv sync --extra vertex`로 해당 의존성을 설치한다.

아래는 전체 도구를 설치하는 경로다. 기존 예제 하나만 검사하려면 첫 줄을 `uv run gap skills install --workflow examples/libero_quickstart/graph`로 바꾸고 해당 예제에 필요한 도구만 설치할 수 있다.

```bash
uv run gap skills install --all
uv run gap skills check --download
uv run gap check
```

두 번째 명령이 도구 구성을 확인하고 가중치를 받는다. 마지막 명령은 이 컴퓨터에서 실행 가능한 기능과 오류별 해결 방법을 보여 준다. 준비가 끝나면 다음 명령으로 새 그래프를 생성하고 검사한다.

```bash
uv run gap generate "Pack all the grocery items into the basket" --out my_grocery
uv run gap run my_grocery --validate-only
```

`my_grocery`는 이 예제에서 정한 출력 폴더다. `--validate-only`는 그래프의 유효성을 검사하고 종료한다. 실제로 물품을 모두 담았는지 확인하려면 그래프에 맞는 LIBERO 과제를 선택해야 한다. 안내서의 실행 형식은 `MUJOCO_GL=egl uv run gap run my_grocery --sim <suite>/<id>`다. `<suite>/<id>`는 해당 과제의 묶음 이름과 식별자로 바꾼다. 안내서는 장보기 예제에 대응하는 구체적인 식별자를 명시하지 않는다.

실행 뒤에는 `uv run gap viz`로 `localhost:9432`에서 기록을 살펴본다. 예를 들어 마지막 물품을 집지 못했다면 그래프가 어떤 단계로 이동했는지 확인하고 시뮬레이터의 성공 판정과 비교한다. 그래프가 끝까지 실행됐어도 물품이 바구니 밖에 남았을 수 있다.

## 실패를 개선하는 세 가지 방법

시뮬레이션에서 같은 동작이 자꾸 실패한다면 무엇을 수정할지 먼저 정한다. 이미 만든 그래프의 분기를 바꿀 때와 신경망이 배울 시연을 다시 만들 때는 필요한 자료와 평가 대상이 다르다.

### 그래프 수정

`agentic-self-learning`에서는 코딩 에이전트가 RoboSimStudio에서 그래프를 실행한 뒤 어느 단계에서 무슨 일이 있었는지 기록을 읽고 그래프를 고친다. README는 MimicGen 과제 4개와 VABAR 과제 3개에서 두 조건을 비교한다. 한 조건에서는 처음부터 인식 결과를 쓰고, 다른 조건에서는 시뮬레이터 내부 상태를 먼저 읽다가 인식 결과로 전환한다. 이때 단계별 점수와 연습에서 제외한 사례의 최종 성공률을 따로 측정한다.

설치가 정상인지 확인하려면 BART 최상위에서 다음 명령을 실행한다. `pytest`까지는 GPU나 유료 에이전트가 필요 없다.

```bash
git submodule update --init agentic-self-learning robosimstudio
cd agentic-self-learning
uv sync --python 3.12
uv run pytest
grep '^robosimstudio = ' pyproject.toml
git -C ../robosimstudio rev-parse HEAD
```

마지막 두 줄은 학습 코드가 요구하는 `rev`와 옆 폴더의 실제 커밋을 비교하는 데 쓰인다. 일치하면 `export ROBOSIMSTUDIO_REPO="$PWD/../robosimstudio"`로 경로를 지정한다. 다르면 [설치 안내서의 버전 확인 절차](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/docs/setup.md#agentic-self-learning)에 따라 요구된 커밋을 저장소 밖에 별도로 받아 그 경로를 지정한다. 학습을 시작하면 유료 에이전트 세션이 열리며 비용 제한 설정인 `max_usd`의 기본값은 15달러다.

### 영상 기반 프로그램 수정

ARISE Harness는 카메라와 로봇 자신의 상태를 읽는 프로그램을 작성한다. 예를 들어 MimicGen Square에서는 로봇 팔이 사각 너트를 핀에 끼우는 작업을 반복한다. 프로그램을 고치는 데 쓴 장면과 평가 장면을 분리해 처음 보는 배치에서도 동작하는지 확인한다.

BART 최상위에서 아래 명령으로 MimicGen 환경을 준비하고 지원 과제를 조회한다. `source` 명령은 이 벤치마크에 맞는 Python 경로를 `PY`에 지정한다. 새 프로그램을 작성하기 전에는 `scripts/write.py`의 `--dry-run`으로 유료 세션이 수행할 작업을 확인한다.

```bash
git submodule update --init arise-harness
cd arise-harness
bash setup/mimicgen.sh
source envs/mimicgen.env
"$PY" scripts/write.py --list
```

### 시연 데이터와 학습 과정 수정

Agentic Data Curation은 시뮬레이터 내부 상태를 바로 읽는 코드로 먼저 과제를 푼다. 이런 코드를 privileged code라고 한다. 에이전트는 이 코드로 시연 데이터를 수집해 신경망을 학습하고, 학습한 모델의 성공률을 바탕으로 시연 생성 코드와 데이터, 학습 설정을 함께 수정한다.

MimicGen Coffee의 초기 모델은 캡슐이 걸려 커피 머신 뚜껑을 닫지 못했다. 개선한 모델은 캡슐을 끼운 뒤 뚜껑까지 닫았다. 공개 모델의 평가부터 시작하려면 BART 최상위에서 다음 명령을 실행한다. `try.sh`는 필요하면 MimicGen을 설치하고 이미 학습한 모델을 평가한다.

```bash
git submodule update --init agentic-data-curation
cd agentic-data-curation
bash try.sh
```

## 결과를 해석하는 기준

[README](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/README.md)는 실제 로봇 시연과 여러 연구의 평가 결과를 함께 소개한다. 수치를 해석할 때는 어떤 과제를 몇 번 실행했는지, 또는 어느 버전의 프로그램을 평가했는지 확인해야 한다.

| 사례 | 연구진이 보고한 결과 | 해석 범위 |
|---|---|---|
| 실제 양팔 로봇의 카드 쌓기 | 50회 중 48회 성공, 성공률 96% | 카드 50장을 연속으로 시도한 결과다. |
| 같은 시연의 작업 속도 | 한 주기 15초, 시간당 240장 | 한 시간인 3,600초를 15초로 나눈 작업 속도다. 성공한 카드만 센 값과 구별한다. |
| ARISE 개선 사례 | policy 36개 버전에 걸쳐 성공률 24.7%에서 95.0%로 상승 | 개요 그림의 대체 텍스트에 나온 수치다. 해당 설명에는 평가 장면 수가 없다. |

VABAR에서 공개 수치와 비교하려면 그래프가 참조한 코드 버전도 맞춰야 한다. 기본 설정은 이웃한 `open-robot-skills`를 찾는데, BART가 받은 버전과 VABAR 연구진이 평가한 버전이 다르다. `VABAR/docs/running_graphs.md`에 지정된 버전으로 별도 폴더를 구성하고 `VABAR_OPEN_ROBOT_SKILLS`가 그 안의 스킬 폴더를 가리키게 한다. 영상 인식이 필요한 그래프는 SAM3 접근 권한과 VLM 설정도 확인한다.

## 한계와 공개 범위

- **개발 상태**는 베타다. 문서와 인터페이스가 바뀔 수 있으며 각 모듈은 의존하는 프로젝트의 커밋을 따로 지정한다.
- 하드웨어 설계 사례인 AGCCD는 수조 바닥의 물체를 꺼내기 위해 그리퍼 기구와 제어 코드를 함께 고친 연구다. 코드는 아직 공개되지 않았다. 진행 중인 GaP1.5, Agentic WAM, RPG도 BART에 설치 폴더가 없다.
- 실제 로봇을 움직이기 전에는 같은 그래프를 시뮬레이션에서 시험한다. [실제 장비 안내](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/.claude/skills/task-to-policy-graph/SKILL.md#a-real-robot-reply-before-you-investigate)는 매 실행 전에 사용자에게 해당 실행을 확인받고 비상 정지 장치와 로봇 팔 주변 공간을 점검하도록 한다.
- ARISE Harness와 Agentic Data Curation에는 MIT, 나머지 다섯 모듈에는 Apache-2.0이 적용된다. 외부 시뮬레이터와 모델 가중치, 장면 자료의 라이선스는 각각 확인해야 한다. [인용 안내](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/README.md#citation)는 사용한 모듈의 논문을 인용하도록 권한다. ARISE Harness와 open-robot-skills에는 별도 논문이 없다.

## 핵심 용어

| 용어 | 뜻 |
|---|---|
| policy graph | 작업 단계, 성공과 실패에 따른 분기, 종료 조건을 기록한 그래프 |
| privileged code | 시뮬레이터가 알고 있는 상태를 직접 읽어 작업을 수행하는 코드 |
| routine | VABAR에 과제별로 포함된 스크립트 풀이 |
| cell | VABAR에서 과제 유형 하나와 난이도 하나를 지정한 평가 단위 |

## 관련 페이지

- [[physical-ai/xie-2026-agentic-robotics|Agentic Robotics]]는 시연 영상으로 작업대를 재현한 다음 실제 로봇에서 생긴 실패를 코드 수정과 데이터 개선에 활용하는 과정을 설명한다.
- [[physical-ai/lu-2026-aspire-agentic-skills-discovery-for|ASPIRE]]는 코딩 에이전트가 검증한 수정을 다른 로봇 과제에서도 재사용하는 방법을 다룬다.
