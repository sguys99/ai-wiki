---
title: "SuperSONIC: Scaling and Unifying Perceptive Skills for Humanoid Loco-manipulation"
type: article
year: 2026
category: physical-ai
raw_path: raw/articles/nvlabs-2026-supersonic-scaling-and-unifying-perceptive.md
raw_filename: "nvlabs-2026-supersonic-scaling-and-unifying-perceptive.md"
source_collection: external
author: "NVIDIA Research"
url: "https://nvlabs.github.io/SuperSONIC/"
publisher: "nvlabs.github.io"
publication_date: "Wed, 23 Dec 2026 00:50:19 GMT"
fetched_at: "2026-12-25T13:14:10+0900"
extractor_tier: "jina"
tags: []
figures:
  - id: fig01
    file: assets/nvlabs-2026-supersonic-scaling-and-unifying-perceptive/fig01.jpg
    raw: raw/articles/nvlabs-2026-supersonic-scaling-and-unifying-perceptive-figures/fig01.jpg
    caption: "Image 1: SuperSONIC robot descending a staircase"
    strategy: fetched
    curated: false
---

> 수집 메모 — `scripts/fetch_article.py` 가 사용자의 명시적 URL 지시에 따라 가져왔다 (CLAUDE.md rule #1 의 자료 수집 예외). 추출 tier: `jina`. 본문은 원문 그대로이며 요약·번역·윤문하지 않았다.
> `category` 는 임시값이므로 Step 3 에서 확정할 것.

---

Prompt:go up the stairs

Scaling and Unifying Perceptive Skills for Humanoid Loco-manipulation

We’ll open-source SuperSONIC and release the tablet app.

0:00 0:00

A Single Policy

In the wild

Long-horizon loco-manipulation

01 / 04

## Apartment cleanup

The robot throws away a bottle from the floor and a used napkin. It takes a tray and a cup to the sink, then finds the keys on the bed and puts them in a backpack.

[Video 83](https://research.nvidia.com/labs/gear/supersonic/videos/web/apartment-abbef81b39fc913c.mp4)
Prompt:go to the target

**System 0**≈ 3,328 h

**System 1**

Sim **8,827.9 h**Real **1,467.5 h**

[Video 84](https://research.nvidia.com/labs/gear/supersonic/videos/web/data-whole-body-a7a544ca81106ab6.mp4)
0:00 0:00

### Whole-body motion data

We train System 0 on human motions retargeted to the G1, teleoperated demonstrations, and synthetic motions. For tasks involving physical interactions, we also capture how the robot moves relative to its surroundings. Stair-climbing motions are paired with terrain meshes, while door-opening motions include synchronized trajectories of the robot’s hands, the handle, and the door.

System 0 · Whole-body control

## Training the base policy

[Video 85](https://research.nvidia.com/labs/gear/supersonic/videos/web/data-motion-0ef8bcd7fe32a9c0.mp4)
0:00 0:00

### Learning from reference motions

We train a single whole-body controller across all four task groups in Isaac Lab. Each task pairs a reference motion with a simulated scene. When the G1 opens a door, for example, it must press the handle to release the latch.

We use reinforcement learning to reward the robot for following the motion as we vary friction and push it off balance. On stairs, the attempt ends if a foot slides too far.

How we train across tasks
We run 524,288 simulations in parallel across 256 GPUs. Each task has its own critic, a network that estimates how much reward the robot can still earn. We use proximal policy optimization (PPO) to update the shared controller from all seven tasks. The controller receives no task label.

### The intention token

[Video 86](https://research.nvidia.com/labs/gear/supersonic/videos/web/intention-33adb0682ea1bf2c.mp4)
0:00 0:00

In this slow-motion illustration, green dots mark the target positions of the pelvis and ankles at 0.1-second intervals.

The **motion token** describes how the body moves. The **intention token** provides additional targets for the hands and body. On stairs, for example, these targets specify where the robot’s feet should land.

Even if the G1 drifts off course, the target footfall stays fixed on the stair. We express the target relative to the robot’s current pelvis position and heading so the controller can adjust the next step.

How the tokens guide the robot
For each of 14 body parts, we sample ten target positions at 0.1-second intervals, from the current frame to 0.9 seconds ahead. The intention encoder compresses these targets into a 32-dimensional token. For manipulation, it can also encode hand trajectories and gripper commands.

On the robot, System 1 predicts both tokens from camera views and body state. System 0 combines them with sensor feedback to update targets for 29 joints at 50 Hz.

Terrain traversal success in simulation
| Training clips | Without global targets | With global targets |
| --- | --- | --- |
| All 39,262 | 97.7% | 99.3% |
| 1,024 long clips | 30.3% | 77.3% |

System 1 · Perceptive policy

## From vision to action

### Architecture

Both System 1 policies plan 80 steps ahead (1.6 seconds). For each step, they predict a motion token and an intention token for System 0, plus a command for each gripper.

**Flow matching.** GR00T 2 Lightning uses a 2-billion-parameter Cosmos Predict 2.5 transformer. For a task like opening a drawer, the model jointly predicts how the robot will move and what its cameras will see.

[Video 87](https://research.nvidia.com/labs/gear/supersonic/videos/web/arch-groot-c07dd42b3abb618d.mp4)
0:00 0:00

### Interface

The instruction tells System 1 what to do. A **visual target** marks a point in the robot’s head-camera image.

For pickup, select a point on the object. For placement, select the spot where the robot should set it down. TAPNext++ tracks the point as the robot moves. A wrist camera keeps the grasp in view when the hand blocks the head camera.

[Video 88](https://research.nvidia.com/labs/gear/supersonic/videos/web/egopair-7523200034a408b0.mp4)
0:00 0:00

Prompt:pick up the object

We added the crosshair to show where to grasp the snack and where to set it down. The edit skips 42 seconds of walking.

### RL post-training

We post-train System 1 in simulation using group relative policy optimization (GRPO), keeping System 0 fixed. Starting from the same initial state and goal, the robot tries different ways to complete the task. We compare each rollout’s final reward with the group average to reinforce behaviors that lead to better outcomes.

**GRPO.** For the autoregressive policy, we update the model using the log probabilities of the action tokens for the steps the robot executed.

**Flow-GRPO.** For the flow-matching policy, we score each denoising step as the model turns noise into an action plan. We exclude unexecuted actions only at the final step.

[Video 89](https://research.nvidia.com/labs/gear/supersonic/videos/web/flow-grpo-85730c15d67c3548.mp4)
0:00 0:00

We scheduled 2,073,600 simulated rollouts for Flow-GRPO training.

Flow-matching policy · Simulation
| Task | Before GRPO | After GRPO |
| --- | --- | --- |
| Placement | 77.7% | 96.1% |
| Pickup | 82.7% | 86.8% |
| Navigation | 99.1% | 99.9% |
| Standard stairs | 99.3% | 99.8% |
| Wide stairs, curved stairs and curbs | 78.5% | 90.9% |

System 2

## Agentic control

System 2 breaks a request into steps and gives System 1 a skill and a target for each step. Astra and Skydive use the same perceptive policy and whole-body controller. Both videos play at 3× speed.

[Video 90](https://research.nvidia.com/labs/gear/supersonic/videos/web/api-delivery-cc31f373711d96d6.mp4)
0:00 0:00

### Five deliveries from one instruction

GPT-6 Astra directed the G1 through eight navigation segments and five deliveries in one 7.5-minute run. It sent commands to System 1 through an API.

When a sofa blocked the approach to the coffee table, Astra chose a waypoint beside it. For the last delivery, the robot opened a cabinet, picked up a bottle from the counter and put it inside.

393 of 489 clips

## Capabilities

[Video 91](https://research.nvidia.com/labs/gear/supersonic/videos/web/preview-candybar-47a32a7cec31c6c0.mp4)
0:00 0:00

Prompt:pick up the object

Pick out a candy bar

[Video 92](https://research.nvidia.com/labs/gear/supersonic/videos/web/view419open-348b28e3c66c8a72.mp4)
0:00 0:00

Prompt:open the target

Open a cabinet under the sink

[Video 93](https://research.nvidia.com/labs/gear/supersonic/videos/web/preview-noodlecup-963854b8c3ee88a1.mp4)
0:00 0:00

Prompt:place the object

Set down a noodle cup

[Video 94](https://research.nvidia.com/labs/gear/supersonic/videos/web/view211close-238256b0d6e12eb3.mp4)
0:00 0:00

Prompt:close the target

Close a room door

[Video 95](https://research.nvidia.com/labs/gear/supersonic/videos/web/view245pick-15ddb0b6994b16c5.mp4)
0:00 0:00

Prompt:pick up the object

Lift an item from a table

[Video 96](https://research.nvidia.com/labs/gear/supersonic/videos/web/take183open-ab2e037ac16e1eef.mp4)
0:00 0:00

Prompt:open the target

Open a white drawer

[Video 97](https://research.nvidia.com/labs/gear/supersonic/videos/web/view298place-c54f3fe694d1568d.mp4)
0:00 0:00

Prompt:place the object

Place a yellow bowl on a chair

[Video 98](https://research.nvidia.com/labs/gear/supersonic/videos/web/atom380open-1b42b4f8ce79c26a.mp4)
0:00 0:00

Prompt:open the target

Open the bottom drawer

[Video 99](https://research.nvidia.com/labs/gear/supersonic/videos/web/bottomclose-06c7fe95c749aa43.mp4)
0:00 0:00

Prompt:close the target

Close the bottom drawer

[Video 100](https://research.nvidia.com/labs/gear/supersonic/videos/web/atom078place-c83552a3b0043417.mp4)
0:00 0:00

Prompt:place the object

Put a paper roll in a cupboard

[Video 101](https://research.nvidia.com/labs/gear/supersonic/videos/web/take704open-3d859feac9324f3b.mp4)
0:00 0:00

Prompt:open the target

Open a door into a room

[Video 102](https://research.nvidia.com/labs/gear/supersonic/videos/web/atom348open-949ef80aa1b83cdc.mp4)
0:00 0:00

Prompt:open the target

Open a cupboard by the counter

[Video 103](https://research.nvidia.com/labs/gear/supersonic/videos/web/preview-scrubber-cfff35aec65a1949.mp4)
0:00 0:00

Prompt:place the object

Drop a scrubber into a basket

[Video 104](https://research.nvidia.com/labs/gear/supersonic/videos/web/view187open-ec7e3aad37136bef.mp4)
0:00 0:00

Prompt:open the target

Open a white drawer

[Video 105](https://research.nvidia.com/labs/gear/supersonic/videos/web/view849pickpatio-b704d72e541a95f0.mp4)
0:00 0:00

Prompt:pick up the object

Pick up an item from a table

[Video 106](https://research.nvidia.com/labs/gear/supersonic/videos/web/preview-basketdrawer-7c1f4c08f38eb5d1.mp4)
0:00 0:00

Prompt:open the target

Open a storage drawer

[Video 107](https://research.nvidia.com/labs/gear/supersonic/videos/web/atom375open-8e68f8eee722c118.mp4)
0:00 0:00

Prompt:open the target

Open a middle drawer

[Video 108](https://research.nvidia.com/labs/gear/supersonic/videos/web/atom004pick-bb5786d785a056fd.mp4)
0:00 0:00

Prompt:pick up the object

Take a paper roll from a drawer

[Video 109](https://research.nvidia.com/labs/gear/supersonic/videos/web/view500open-f37ddbd6a1ef2a8b.mp4)
0:00 0:00

Prompt:open the target

Open the drawer below a microwave

[Video 110](https://research.nvidia.com/labs/gear/supersonic/videos/web/atom004place-b4d23287cddd73d9.mp4)
0:00 0:00

Prompt:place the object

Put a roll on the counter

[Video 111](https://research.nvidia.com/labs/gear/supersonic/videos/web/take491open-142842b674943c49.mp4)
0:00 0:00

Prompt:open the target

Open a cabinet by the microwave

[Video 112](https://research.nvidia.com/labs/gear/supersonic/videos/web/preview-stapler-b98c420db3ed90b6.mp4)
0:00 0:00

Prompt:pick up the object

Lift a stapler

[Video 113](https://research.nvidia.com/labs/gear/supersonic/videos/web/take684open-17571330356652af.mp4)
0:00 0:00

Prompt:open the target

Open a white door

[Video 114](https://research.nvidia.com/labs/gear/supersonic/videos/web/view033open-40eda48ad09359f0.mp4)
0:00 0:00

Prompt:open the target

Open a supply drawer

Real world · Unitree G1

### 94% Tabletop pickup success

We tested 100 objects in each pickup setting. The G1 picked up 94 from a table, 78 from the floor and 87 from ten other locations, including couches and drawers.

Each trial allowed the robot up to **two retries** without human help.

Success by task
| Task | Trials | Success |
| --- | --- | --- |
| Tabletop pickup | 100 | 94% |
| Ground pickup | 100 | 78% |
| Pickup across 10 locations | 100 | 87% |
| Placement at a visual target | 100 | 88% |
| Opening doors, cabinets and drawers | 105 | 78% |

What did we test?
We used 100 distinct objects for each pickup and placement task. For pickup on the floor and table, we varied each object’s position and orientation. For placement, a crosshair marked the destination at one of ten locations. The opening trials covered five doors, five cabinets and five drawers.

Reusing demonstrations across controllers

In a separate test with 30 objects, we reused tabletop demonstrations from an earlier controller. We either encoded the operator’s movements directly or fitted new tokens to reproduce how the original controller responded at each step.

Tabletop pickup · 30 objects
| Controller and method | Success |
| --- | --- |
| Original controller | 86.7% |
| Direct re-encoding | 63.3% |
| Controller 1 · Fitted tokens | 86.7% |
| Controller 2 · Fitted tokens | 96.7% |

Simulation · Pickup and placement before and after GRPO

Flow-GRPO raised pickup success from 82.7% to 86.8% and placement success from 77.7% to 96.1%. Floor and tabletop trials carry equal weight.

For pickup, the robot had to lift the object at least 5 cm and hold it clear of its support for one second. Placement began with the object in hand. We counted stable releases on the intended surface within 30 cm of the target.

Success by task and surface
| Task | Before GRPO | After GRPO |
| --- | --- | --- |
| Pick up · Tabletop | 78.2% | 85.1% |
| Pick up · Floor | 87.3% | 88.5% |
| Place · Tabletop | 88.8% | 95.7% |
| Place · Floor | 66.6% | 96.4% |

![Image 1: SuperSONIC robot descending a staircase](https://nvlabs.github.io/SuperSONIC/media/hw-reference.jpg)

Drag to rotate or select a component to inspect it G1 Thor YAM v4 · GEAR head · [Model credits](https://nvlabs.github.io/SuperSONIC/credits.html)

## App

SuperSONIC makes operating a robot feel like playing a game! We’ll release the tablet app shown here.

[Video 115](https://research.nvidia.com/labs/gear/supersonic/videos/web/app-floor-7b8ad8bd06a02198.mp4)
0:00 0:00

### System 0 · Whole-body motion

| Task group | Clips | Hours |
| --- | --- | --- |
|  | 789,189 | 1,882.9 |
|  | 39,262 | 108.1 |
|  | 611,128 | 1,331.4 |
|  | 2,894 | 5.43 |
|  | 1,442,473 | ≈ 3,328 |

Scene interaction groups four of the seven training tasks. It covers sitting on a chair (4.2 h) and opening drawers (0.45 h), office doors (0.40 h) and refrigerators (0.38 h).

Motion tracking includes 650 hours of BONES motion capture and 363.4 hours of teleoperated G1 pickups. Pick and place includes 305,564 clips and their mirrored copies.

### System 1 · Perceptive policy

1,467.5 h

Operators guide the G1 with a VR headset and handheld controllers. We align the camera views, robot states and commands at 50 Hz. A vision-language model divides these demonstrations into individual skills.

Of the 1,467.5 hours of real data, accounts for 1,257.4 hours across 440,234 episodes, including mirrored copies. System 1 also trains on 68,214 episodes.

Simulation
| Task | Episodes | Hours |
| --- | --- | --- |
|  | 1,531,465 | 5,425.9 |
|  | 1,260,000 | 1,813.0 |
|  | 556,094 | 1,589.0 |
| Simulation total | 3,347,559 | 8,827.9 |

Each visual replay counts as one episode. We generated simulated grasps from 6,463 floor pickups and 14,197 tabletop pickups. We rendered each of the 84,000 terrain trajectories 15 times.
