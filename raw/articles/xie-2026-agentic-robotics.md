---
title: "Agentic Robotics"
type: article
year: 2026
category: physical-ai
raw_path: raw/articles/xie-2026-agentic-robotics.md
raw_filename: "xie-2026-agentic-robotics.md"
source_collection: external
author: "Shuangyu Xie, Kaiyuan Chen, Uksang Yoo, Xinyue Zhu, Ken Goldberg"
url: "https://berkeleyautomation.github.io/agentic-robotics/"
publisher: "berkeleyautomation.github.io"
fetched_at: "2026-12-19T19:50:48+0900"
extractor_tier: "chrome"
tags: []
figures:
  - id: fig01
    file: assets/xie-2026-agentic-robotics/fig01.jpg
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig01.jpg
    caption: "두 제어 접근법 사이에 Agentic Robotics를 배치한 원문 삽화"
    strategy: fetched
    curated: false
  - id: fig02
    file: assets/xie-2026-agentic-robotics/fig02.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig02.png
    caption: "실제 시연에서 ROS 2 코드까지의 세 단계와 실패 영상이 돌아가는 두 경로"
    strategy: crop
    curated: false
  - id: fig03
    file: assets/xie-2026-agentic-robotics/fig03.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig03.png
    caption: "공구 분류, 도구 뒤집기, 글자 배열, 케이블 풀기를 나란히 보여 주는 시뮬레이션"
    strategy: screenshot
    curated: false
  - id: fig04
    file: assets/xie-2026-agentic-robotics/fig04.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig04.png
    caption: "RoboSimStudio에서 로봇이 파란 가이드 위로 케이블을 들어 올린 장면"
    strategy: screenshot
    curated: false
  - id: fig05
    file: assets/xie-2026-agentic-robotics/fig05.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig05.png
    caption: "공구 분류부터 케이블 배선까지 VABAR가 제시한 여섯 가지 조작 과제"
    strategy: crop
    curated: false
  - id: fig06
    file: assets/xie-2026-agentic-robotics/fig06.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig06.png
    caption: "GaP의 물체 옮기기 그래프에서 다음 물체로 넘어가는 경로와 실패 후 재시도 경로"
    strategy: screenshot
    curated: false
  - id: fig07
    file: assets/xie-2026-agentic-robotics/fig07.jpg
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig07.jpg
    caption: "코드 수정에 영향을 주는 네 조건과 반복 횟수에 따른 성공률 평가 방법"
    strategy: fetched
    curated: false
  - id: fig08
    file: assets/xie-2026-agentic-robotics/fig08.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig08.png
    caption: "커피 캡슐이 기울어 뚜껑이 걸린 경우와 캡슐이 들어가 뚜껑이 닫힌 경우"
    strategy: screenshot
    curated: false
  - id: fig09
    file: assets/xie-2026-agentic-robotics/fig09.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig09.png
    caption: "AGCCD 시뮬레이션에서 물체를 잡은 그리퍼의 구조와 접촉 위치"
    strategy: screenshot
    curated: false
  - id: fig10
    file: assets/xie-2026-agentic-robotics/fig10.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig10.png
    caption: "Flip Anything 첫 버전에서 도구 24개를 각각 15회씩 시험한 결과"
    strategy: screenshot
    curated: false
  - id: fig11
    file: assets/xie-2026-agentic-robotics/fig11.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig11.png
    caption: "Flip Anything 36번째 버전에서 도구 22개가 성공률 90% 이상을 기록한 화면"
    strategy: screenshot
    curated: false
  - id: fig12
    file: assets/xie-2026-agentic-robotics/fig12.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig12.png
    caption: "Push-Alphabet의 흩어진 글자 블록 일곱 개와 초록색 목표 위치"
    strategy: screenshot
    curated: false
  - id: fig13
    file: assets/xie-2026-agentic-robotics/fig13.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/fig13.png
    caption: "두 로봇 팔이 블록을 밀어 AUTOLAB 순서로 배치한 시뮬레이션 장면"
    strategy: screenshot
    curated: false
  - id: fig14
    file: assets/xie-2026-agentic-robotics/page-full.png
    raw: raw/articles/xie-2026-agentic-robotics-figures/page-full.png
    caption: "연구 개요와 프로젝트별 자료, 참고문헌, 보도 목록을 포함한 원문 전체 화면"
    strategy: screenshot
    curated: false
---

> 수집 메모 — `scripts/fetch_article.py` 가 사용자의 명시적 URL 지시에 따라 가져왔다 (CLAUDE.md rule #1 의 자료 수집 예외). 추출 tier: `chrome`. 본문은 원문 그대로이며 요약·번역·윤문하지 않았다.
> `category` 는 임시값이므로 Step 3 에서 확정할 것.

---

[Four AUTOLab robots working in a row along the lab's window bench, simulated](https://berkeleyautomation.github.io/agentic-robotics/assets/hero.mp4)

Every policy on this page is self-learned with the Agentic Robotics framework: zero lines of code from humans.

- [VABAR [7] tool sorting Franka](https://berkeleyautomation.github.io/vabar-website/)
- [FlipAnything YAM, bimanual](https://berkeleyautomation.github.io/flipanything)
- [Push-Alphabet UR5e, bimanual](https://arxiv.org/html/2608.18227v1)
- [Cable untangling ABB YuMi](https://sites.google.com/view/sgtm2)

# Agentic Robotics

A new approach to controlling robots

Shuangyu Xie, Kaiyuan Chen, Uksang Yoo, Xinyue Zhu, Ken Goldberg

UC Berkeley AUTOLab · [autolab.berkeley.edu](https://autolab.berkeley.edu/), NVIDIA

NEW (17 Dec 2026) All our code is now released open for developers: [BART: Berkeley Agentic Robotics Toolkit](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit)

As of November 2026, the AUTOLab (UC Berkeley) pipeline for Agentic Robotics for Variational Automation tasks takes as input a short video of a robot or human performing a task.

- (1) Real2Sim: the video is provided to an agent such as Astra with a short textual summary of the task + RoboSimStudio + the desired target robot and sensing hardware specs + any other available environment geometry or specs. The agent combines these to build a detailed Newton physics simulation that visually matches the input video.
- (2) Code generation: the Graph-as-Policy (GaP) harness takes the Newton simulation as input + expected task variation range and creates and self-improves a robot computation graph that reliably and quickly performs the task for all/most initial states within the task variation range.
- (3) Sim2Real: the computation graph is exported and converted into ROS2 for execution in real rollouts. Performance feedback is provided to Step 2 for additional self-improvement. Note that no agent is required to run the final ROS2 code.

## Abstract

There have been two approaches to controlling robots: (1) model-based, where engineers model, program and tune each application, and (2) model-free, where large VLA or ACT models are trained on large datasets of physical demonstrations.

Agentic Robotics (AR) is a third approach. In Agentic Robotics, multi-agent LLM systems write, test, diagnose and iteratively improve structured robot programs, largely offline, and increasingly build the simulations those programs are tested in. This website places it between the model-based and model-free traditions, describes the pipeline we are building at AUTOLab, and lists current projects.

## 1 What is Agentic Robotics?

> Agentic Robotics uses multi-agent AI systems to write, test, diagnose, and iteratively improve structured robot programs, largely offline. Ken Goldberg [1]

Given a task description, a frontier LLM and VLM system composes a library of clearly defined, modular robot skills, which can include VLA policies, into an interpretable robot control system. The pipeline has five components: one human demonstration as the input, three stages that do the work, and ROS2 code as the output. The three stages are (1) Real2Sim, (2) code generation with GaP and recursive self-improvement (RSI), and (3) Sim2Real. Five properties follow from this definition.

- AR does not need any demonstration data. A single real demonstration serves as evidence for building a simulation of the task, rather than as training data [[5]](https://berkeleyautomation.github.io/agentic-robotics/#ref5).
- Agents build the simulation. With agentic inverse physics, an agent fits a physics model that reproduces a real video. Real-world failures return to the agents as new evidence.
- Graph-based GaP harness. A manipulation system has separate modules for perception, grasp selection, motion planning, force control and failure recovery. Coding agents generate these modules, test them, and improve both the individual skills and the code for the task [[2]](https://berkeleyautomation.github.io/agentic-robotics/#ref2).
- Self-learning runs at scale. Because the learning happens in simulation, thousands of trials can run in parallel and faster than real time [[1]](https://berkeleyautomation.github.io/agentic-robotics/#ref1). Each round, the agent runs hundreds of episodes, groups the failures and rewrites the code; Flip Anything ran 360 simulated episodes per round over 36 policy versions [[6]](https://berkeleyautomation.github.io/agentic-robotics/#ref6).
- Agents work offline to generate interpretable ROS2 graphs and code. Agents can be slow because the work happens offline. The robot runs exported, lightweight, ROS2-compatible code and never a frontier model in its inner control loop.

## 2 A third path between two cultures

Robotics has two dominant cultures [[3]](https://berkeleyautomation.github.io/agentic-robotics/#ref3). Agentic Robotics aims to combine the generality of frontier models with the speed, reliability and interpretability of executable robot programs.

![Two figures, labelled Model-Based and Model-Free, each holding one end of a chain; the link joining the two halves is labelled Agentic Robotics](https://berkeleyautomation.github.io/agentic-robotics/assets/two_cultures.jpg)

Figure 1. Agentic Robotics as the link between the model-based and model-free cultures. Image from Goldberg [[1]](https://berkeleyautomation.github.io/agentic-robotics/#ref1).

|  | Model-based engineering | Model-free and VLA | Agentic Robotics |
|---|---|---|---|
| Strength | Fast, interpretable and highly reliable | Potential to adapt more broadly | Frontier-model generality with the reliability of executable programs |
| Cost | Substantial human engineering for each new task | Not yet reliable enough for industrial uses | — |

Table 1. Three approaches to robot intelligence, after Goldberg [[1]](https://berkeleyautomation.github.io/agentic-robotics/#ref1).

## 3 Agentic Robotics

Three stages connect one real demonstration, the input, to ROS2 code, the output, that runs reliably on a real robot. (1) Real2Sim: inverse physics (Block 2) builds a simulation from the demonstration. (2) Code generation: self-learning improves a Graph-as-Policy program [[2]](https://berkeleyautomation.github.io/agentic-robotics/#ref2) in that simulation across the variation ranges. (3) Sim2Real: real rollouts (Blocks 5 and 7) test the exported code with no agent on the robot, and failure videos go back either to the simulation or to the code.

|  | 1. Real2Sim | 2. Code Generation | 3. Sim2Real |
|---|---|---|---|
| Input | Video of a human performing the task; desired cameras, sensors and robot specs; task geometry and materials | Task variation ranges; detailed parameterized Newton physics simulation | ROS2 graph / code for the desired sensors and robot |
| Tools | RSS, Newton, SuperDex | GaP skill library, GaP harness, frontier LLM, Newton engine | Real sensors and robot |
| Method | Compare the simulation with the real video and revise it | Recursive self-improvement of the robot control graph / code. Objective: maximize success rate and minimize cycle time | Iterative self-improvement using real robot rollouts with task variation; failures are reported using videos |
| Output | Detailed parameterized Newton physics simulation | ROS2 graph / code for the desired sensors and robot | Revised ROS2 graph / code for the desired sensors and robot |

Table 2. The Agentic Robotics pipeline, after K. Goldberg (7 November 2026).

[Agentic Robotics system diagram](https://berkeleyautomation.github.io/agentic-robotics/#fig2)

Figure 2. Agentic Robotics with RSS + GaP, in three stages: Real2Sim, Code Generation and Sim2Real. No agent runs to the right of the red break: the robot runs the exported ROS2 code. Solid arrows are forward flow; dashed arrows are feedback. *A frontier LLM using the GaP skill library, GaP harness and Newton engine. Images: human hands in the Siemens tool-sorting demonstration (Block 1) and YAM robots on the same task, in simulation (Block 5). Block numbering follows K. Goldberg's revision of the research agenda (21 September 2026).

## 4 The Pipeline

### 4.1 Inverse physics and benchmarks for Real2Sim

[rss.mp4](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/rss.mp4)

Preprint · Oct 2026 arXiv:2610.18835

#### RoboSimStudio: An Interactive Toolkit for Human and Agent Rapid Real2Sim of Robot Manipulation Tasks

Kaiyuan Chen<sup>2,*</sup>, Shuangyu Xie<sup>2,*</sup>, Uksang Yoo<sup>2</sup>, Xinyue Zhu<sup>2</sup>, Cael Magner<sup>2</sup>, Alvin Zhu<sup>2</sup>, Daehwa Kim<sup>2</sup>, Eric Heiden<sup>1</sup>, Erwin Coumans<sup>1</sup>, Miles Macklin<sup>1</sup>, Spencer Huang<sup>1</sup>, Ken Goldberg<sup>2</sup>

<sup>1</sup>NVIDIA · <sup>2</sup>UC Berkeley · <sup>*</sup>Equal contribution

An interactive toolkit on Newton that lets humans and coding agents rapidly rebuild a real manipulation task as a physics simulation (Block 2A).

[Project Page](https://robosimstudio.github.io) / [arXiv](https://arxiv.org/abs/2610.18835) / [PDF](https://robosimstudio.github.io/robosimstudio.pdf) / [Code](https://github.com/robosimstudio/robosimstudio)

[Tool sorting](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/vabar_tool-sorting.mp4)

[Tool hanging](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/vabar_tool-hanging.mp4)

[Gear meshing](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/vabar_gear-meshing.mp4)

[Syringe packing](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/vabar_syringe-packing.mp4)

[Cable insertion](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/vabar_cable-insertion.mp4)

[Cable routing](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/vabar_cable-routing.mp4)

New Benchmark · 2026

#### VABAR: A Variational Automation Benchmark for Agentic Robotics

Shuangyu Xie<sup>3,*</sup>, Kaiyuan Chen<sup>3,*</sup>, Uksang Yoo<sup>3,*</sup>, Xinyue Zhu<sup>3</sup>, Meadow Shen<sup>3</sup>, Jaimyn Drake<sup>3</sup>, Eugen Solowjow<sup>1</sup>, Lionel Gulich<sup>2</sup>, Alexander Millane<sup>2</sup>, Rafael Cathomen<sup>2</sup>, Tuur Stuyck<sup>2</sup>, Sangeeta Subramanian<sup>2</sup>, Yichao Pan<sup>2</sup>, Bruce McGowan<sup>2</sup>, Michael Benedict<sup>2</sup>, Linxi Fan<sup>2</sup>, Yuke Zhu<sup>2</sup>, Spencer Huang<sup>2</sup>, Ken Goldberg<sup>3</sup>

<sup>1</sup>Siemens · <sup>2</sup>NVIDIA · <sup>3</sup>UC Berkeley · <sup>*</sup>Equal contribution

Six manipulation task classes from industrial, medical and infrastructure applications, with standardized variation, two difficulty levels and a 33-skill library, on Newton.

[Project Page](https://berkeleyautomation.github.io/vabar-website/) / [Code](https://github.com/BerkeleyAutomation/VABAR)

### 4.2 GaP for Code Generation + RSI

[gap.mp4](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/gap.mp4)

CoRL 2026 Spotlight · top 3.4%

#### GaP: A Graph-as-Policy Multi-Agent Self-Learning Harness for Variational Automation Tasks

Kaiyuan Chen<sup>3,*</sup>, Shuangyu Xie<sup>3,*</sup>, Letian Fu<sup>3</sup>, Justin Yu<sup>3</sup>, William Pacini<sup>3</sup>, Sandeep Bajamahal<sup>3</sup>, Hudson Kim<sup>3</sup>, Jaimyn Drake<sup>3</sup>, Daehwa Kim<sup>3</sup>, Haoru Xue<sup>3</sup>, Jonathan Francis<sup>1</sup>, Christian Juette<sup>1</sup>, Peter Schaldenbrand<sup>1</sup>, Muhammet Yunus Seker<sup>1</sup>, Ruwan Wickramarachchi<sup>1</sup>, Uksang Yoo<sup>3</sup>, Guanzhi Wang<sup>2</sup>, Adithyavairavan Murali<sup>2</sup>, Balakumar Sundaralingam<sup>2</sup>, S. Shankar Sastry<sup>3</sup>, Spencer Huang<sup>2</sup>, Yuke Zhu<sup>2</sup>, Linxi "Jim" Fan<sup>2</sup>, Ken Goldberg<sup>3</sup>

<sup>1</sup>Bosch · <sup>2</sup>NVIDIA · <sup>3</sup>UC Berkeley · <sup>*</sup>Equal contribution

Multiple coding agents write, verify and optimize a robot policy represented as a graph of modular skills, then export lightweight ROS2-compatible code to real robots.

[Project Page](https://graph-robots.github.io/gap/) / [arXiv](https://arxiv.org/abs/2607.05369) / [Code](https://github.com/graph-robots/graph-as-policy) / [Docs](https://graph-robots.github.io/graph-as-policy/) / [Skills Library](https://github.com/graph-robots/open-robot-skills)

![Overview of the study: model choice, skill prior, task feedback structure and curriculum are varied in a self-learning loop on VABAR and MimicGen tasks](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/study.jpg)

New Preprint · Nov 2026 arXiv:2611.09030

#### A Controlled Study of Models, Skills, Feedback, and Curriculum in Agentic Robotics

Kaiyuan Chen<sup>3,*</sup>, Xinyue Zhu<sup>3,*</sup>, Shuangyu Xie<sup>3</sup>, Uksang Yoo<sup>3</sup>, Thi Thu Phuong Luong<sup>1</sup>, Marcus Gualtieri<sup>1</sup>, Christian Juette<sup>1</sup>, Liu Ren<sup>1</sup>, Spencer Huang<sup>2</sup>, Ken Goldberg<sup>3</sup>

<sup>1</sup>Bosch · <sup>2</sup>NVIDIA · <sup>3</sup>UC Berkeley · <sup>*</sup>Equal contribution

A controlled simulation study of the self-learning loop over nine manipulation tasks, 631 experiment configurations and 28K coding-agent rollouts. The bottleneck is often not access to information, but turning it into the right policy update.

[Project Page](https://graph-robots.github.io/agentic-self-learning/) / [arXiv](https://arxiv.org/abs/2611.09030) / [Code](https://github.com/graph-robots/agentic-self-learning)

### 4.3 Agentic Data Curation for policy training

[adc.mp4](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/adc.mp4)

New Preprint · Dec 2026 arXiv:2612.06252

#### Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates

Xinyue Zhu<sup>2</sup>, Shuangyu Xie<sup>2</sup>, Kaiyuan Chen<sup>2</sup>, Uksang Yoo<sup>2</sup>, Yuke Zhu<sup>1</sup>, Linxi Fan<sup>1</sup>, Spencer Huang<sup>1</sup>, Ken Goldberg<sup>2</sup>

<sup>1</sup>NVIDIA · <sup>2</sup>UC Berkeley

Coding agents write privileged code that generates demonstrations, train policies on them, analyze the failures and refine the code, the data and the training recipe: 98.0% average policy success on eleven single tasks.

[Project Page](https://yolandaxzhu.com/agentic-data-curation/) / [arXiv](https://arxiv.org/abs/2612.06252) / [Code](https://github.com/YolandaXZhu/agentic-data-curation)

### 4.4 Agentic gripper design

[agccd.mp4](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/agccd.mp4)

New Preprint · 2026

#### AGCCD: Agentic Gripper and Controller Co-Design with Causal Failure Tracing

Uksang Yoo, Anton Kourakin, Alvin Zhu, Kaiyuan Chen, Shuangyu Xie, Cael Magner, Ken Goldberg

UC Berkeley

Agents design a gripper mechanism together with the control code that operates it, trace failures in simulation to their causes and revise both. In preliminary simulation experiments, it completes all six manipulation tasks.

[Project Page](https://agentic-design.github.io/) / [PDF](https://agentic-design.github.io/assets/paper/agccd.pdf)

### 4.5 Case Studies

[flip.mp4](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/flip.mp4)

CoRL 2026 Late-Breaking Result

#### Flip Anything

Shuangyu Xie, Kaiyuan Chen, Ken Goldberg

UC Berkeley

A coding agent writes a bimanual policy to turn any tool face down, reads its own simulated failures and rewrites the code: 24.7% to 95.0% success on 24 tools over 36 versions.

[Project Page](https://berkeleyautomation.github.io/flipanything)

[push.mp4](https://berkeleyautomation.github.io/agentic-robotics/assets/projects/push.mp4)

arXiv:2608.18227 Aug 2026

#### Revisiting the "Push-T" Robot Manipulation Task with Agentic Robotics

Shuangyu Xie, Kaiyuan Chen, Ken Goldberg

UC Berkeley

Push-Alphabet: two UR5e arms push seven letter blocks into a row that spells AUTOLAB, planned by a multi-letter MPC skill inside a GaP graph.

[arXiv](https://arxiv.org/abs/2608.18227) / [HTML](https://arxiv.org/html/2608.18227v1)

## 5 Limitations and open problems

Physics models remain imperfect. Active and curriculum-based self-learning need to become more efficient, and robustness and speed must be tuned in both simulation and physical systems. Safety-critical applications will require stronger verification and validation. Coding agents are slow, which suits offline policy development but not every form of real-time adaptation, and it is not yet known whether the architecture scales to open-ended generalist robots or humanoids [[1]](https://berkeleyautomation.github.io/agentic-robotics/#ref1).

## References

- K. Goldberg (UC Berkeley). [Goosebumps: a paradigm shift is occurring in robotics](https://x.com/Ken_Goldberg/status/2100986412762087909). Essay, September 2026.
- K. Chen<sup>3,*</sup>, S. Xie<sup>3,*</sup>, L. Fu<sup>3</sup>, J. Yu<sup>3</sup>, W. Pacini<sup>3</sup>, S. Bajamahal<sup>3</sup>, H. Kim<sup>3</sup>, J. Drake<sup>3</sup>, D. Kim<sup>3</sup>, H. Xue<sup>3</sup>, J. Francis<sup>1</sup>, C. Juette<sup>1</sup>, P. Schaldenbrand<sup>1</sup>, M. Y. Seker<sup>1</sup>, R. Wickramarachchi<sup>1</sup>, U. Yoo<sup>3</sup>, G. Wang<sup>2</sup>, A. Murali<sup>2</sup>, B. Sundaralingam<sup>2</sup>, S. S. Sastry<sup>3</sup>, S. Huang<sup>2</sup>, Y. Zhu<sup>2</sup>, L. "Jim" Fan<sup>2</sup>, K. Goldberg<sup>3</sup>. [GaP: A Graph-as-Policy multi-agent self-learning harness for Variational Automation tasks](https://graph-robots.github.io/gap/). Conference on Robot Learning (CoRL), 2026. <sup>1</sup>Bosch, <sup>2</sup>NVIDIA, <sup>3</sup>UC Berkeley; <sup>*</sup>equal contribution.
- K. Goldberg (UC Berkeley). [A tale of two cultures: can agentic coding close the gap?](https://bit.ly/Agentic-Robotics-plenary-by-Ken-Goldberg) Plenary, IEEE ICRA, Vienna, June 2026.
- Ambi Robotics. [Agentic Robotics solves an industrial robotics problem](https://www.ambirobotics.com/blog/agentic-robotics/). September 2026.
- [The 100,000 year robot data gap](https://bit.ly/Robot-Data-Gap). Science Robotics, editorial, August 2025.
- S. Xie, K. Chen, K. Goldberg (UC Berkeley). [Flip Anything](https://berkeleyautomation.github.io/flipanything). Conference on Robot Learning (CoRL), Late-Breaking Result, 2026.
- S. Xie<sup>3,*</sup>, K. Chen<sup>3,*</sup>, U. Yoo<sup>3,*</sup>, X. Zhu<sup>3</sup>, M. Shen<sup>3</sup>, J. Drake<sup>3</sup>, E. Solowjow<sup>1</sup>, L. Gulich<sup>2</sup>, A. Millane<sup>2</sup>, R. Cathomen<sup>2</sup>, T. Stuyck<sup>2</sup>, S. Subramanian<sup>2</sup>, Y. Pan<sup>2</sup>, B. McGowan<sup>2</sup>, M. Benedict<sup>2</sup>, L. Fan<sup>2</sup>, Y. Zhu<sup>2</sup>, S. Huang<sup>2</sup>, K. Goldberg<sup>3</sup>. [VABAR: A Variational Automation Benchmark for Agentic Robotics](https://berkeleyautomation.github.io/vabar-website/). 2026. <sup>1</sup>Siemens, <sup>2</sup>NVIDIA, <sup>3</sup>UC Berkeley; <sup>*</sup>equal contribution.
- X. Zhu<sup>2</sup>, S. Xie<sup>2</sup>, K. Chen<sup>2</sup>, U. Yoo<sup>2</sup>, Y. Zhu<sup>1</sup>, L. Fan<sup>1</sup>, S. Huang<sup>1</sup>, K. Goldberg<sup>2</sup>. [Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates](https://arxiv.org/abs/2612.06252). arXiv:2612.06252, December 2026. <sup>1</sup>NVIDIA, <sup>2</sup>UC Berkeley.
- K. Chen<sup>3,*</sup>, X. Zhu<sup>3,*</sup>, S. Xie<sup>3</sup>, U. Yoo<sup>3</sup>, T. T. P. Luong<sup>1</sup>, M. Gualtieri<sup>1</sup>, C. Juette<sup>1</sup>, L. Ren<sup>1</sup>, S. Huang<sup>2</sup>, K. Goldberg<sup>3</sup>. [A Controlled Study of Models, Skills, Feedback, and Curriculum in Agentic Robotics](https://arxiv.org/abs/2611.09030). arXiv:2611.09030, November 2026. <sup>1</sup>Bosch, <sup>2</sup>NVIDIA, <sup>3</sup>UC Berkeley; <sup>*</sup>equal contribution.
- U. Yoo, A. Kourakin, A. Zhu, K. Chen, S. Xie, C. Magner, K. Goldberg (UC Berkeley). [AGCCD: Agentic Gripper and Controller Co-Design with Causal Failure Tracing](https://agentic-design.github.io/). Preprint, 2026.

## In the news

- Cade Metz, Erin Griffith and Mike Kai Chen. [Arm Race: Inside the Labs Trying to Build Intelligent Robots](https://www.nytimes.com/2026/12/17/science/intelligent-robots-ai.html). The New York Times, 17 December 2026.
- Evan Ackerman. [Can Agentic Robotics Solve Robotics’ Data-Scaling Problem?](https://spectrum.ieee.org/agentic-robotics)IEEE Spectrum, 9 November 2026.
- Jason Pohl. [Recent advances in AI are creating a ‘paradigm shift’ for robotics](https://news.berkeley.edu/2026/11/09/recent-advances-in-ai-are-creating-a-paradigm-shift-for-robotics/). UC Berkeley News, 9 November 2026.
