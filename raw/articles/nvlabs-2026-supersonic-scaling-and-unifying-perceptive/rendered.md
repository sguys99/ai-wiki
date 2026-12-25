> https://nvlabs.github.io/SuperSONIC/ | 2026-12-25 | scripts/fetch_article.py (Chromium, full body, tabs and dialogs)

[GEAR Generalist Embodied Agent Research](https://nvlabs.github.io/SuperSONIC/#overview)

[stairrun-ff0eb8797a378171.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/stairrun-ff0eb8797a378171.mp4)

Prompt:go up the stairs

# Super SONIC

Scaling and Unifying Perceptive Skills for Humanoid Loco-manipulation

[Tech report](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf)[Authors](https://nvlabs.github.io/SuperSONIC/#authors)Code Coming soon

We’ll open-source SuperSONIC and release the tablet app.

0:000:00

A Single Policy

In the wild

Long-horizon loco-manipulation

01 / 04

## Apartment cleanup

The robot throws away a bottle from the floor and a used napkin. It takes a tray and a cup to the sink, then finds the keys on the bed and puts them in a backpack.

[apartment-abbef81b39fc913c.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/apartment-abbef81b39fc913c.mp4)Prompt:go to the target

## Training data

System 0≈ 3,328 h

System 1

Sim 8,827.9 hReal 1,467.5 h

[data-whole-body-a7a544ca81106ab6.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/data-whole-body-a7a544ca81106ab6.mp4)

0:000:00

### Whole-body motion data

We train System 0 on human motions retargeted to the G1, teleoperated demonstrations, and synthetic motions. For tasks involving physical interactions, we also capture how the robot moves relative to its surroundings. Stair-climbing motions are paired with terrain meshes, while door-opening motions include synchronized trajectories of the robot’s hands, the handle, and the door.

[data-pick-place-13a4f118a6c91532.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/inline/data-pick-place-13a4f118a6c91532.mp4)

0:000:00

### Real to Sim to Real

Operators demonstrated 20,660 pickups on the G1. In simulation, we varied the robot’s reach and adjusted each object’s position and orientation to match where the gripper closed. We kept 185,504 successful pickups across 821 objects and replayed them in different settings to create 1,531,465 training episodes.

The real pick-and-place data includes the original demonstrations and their mirrored copies. Together they account for 440,234 episodes and 1,257.4 hours.

[data-real-80c671f1a84e2c02.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/inline/data-real-80c671f1a84e2c02.mp4)

0:000:00

### Reusing demonstrations across controllers

We collected about 90% of our real-world demonstrations with earlier versions of System 0. The same motion token can produce a different step or reach with a new controller. We use motion retokenization to find new tokens that match the original controller’s joint torques and its response to small disturbances. We train System 1 on those tokens alongside the original observations, goals and gripper commands.

[data-open-close-4db7ccbeb440e844.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/hq/data-open-close-4db7ccbeb440e844.mp4)

0:000:00

### Opening and closing doors and drawers

We train System 1 on 210.1 hours of demonstrations in which operators guide the G1 to open and close doors and drawers. In the first frame of each episode, we mark a point near the handle and track it until the door or drawer is fully open or closed. We pair these visual targets with the corresponding whole-body motions and gripper commands.

[data-terrain-e016d5645edfa25b.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/inline/data-terrain-e016d5645edfa25b.mp4)

0:000:00

### Stairs, curbs and platforms

We render each of 84,000 trajectories 15 times, varying the lighting, materials and camera positions. On stairs, we can extend the visible flight beyond the recorded path so the robot sees more steps ahead while following the same footfalls.

[field-navigation-06b14b3aff8e4a12.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/inline/field-navigation-06b14b3aff8e4a12.mp4)

0:000:00

### How we train navigation

We generate all navigation demonstrations in simulation across 3,382 indoor and outdoor scenes. After adding obstacles and pedestrians, we plan a route to the goal marked in the head-camera image. As the G1 walks, we replan from its current pose to account for tracking errors and moving pedestrians.

Step through a simulated pedestrian encounter

1 / 5

The robot waits for a pedestrian to pass. Green traces the robot’s path, orange traces the pedestrian’s path and purple dashes show the planned route.

System 0 · Whole-body control

## Training the base policy

[data-motion-0ef8bcd7fe32a9c0.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/data-motion-0ef8bcd7fe32a9c0.mp4)

0:000:00

### Learning from reference motions

We train a single whole-body controller across all four task groups in Isaac Lab. Each task pairs a reference motion with a simulated scene. When the G1 opens a door, for example, it must press the handle to release the latch.

We use reinforcement learning to reward the robot for following the motion as we vary friction and push it off balance. On stairs, the attempt ends if a foot slides too far.

How we train across tasks

We run 524,288 simulations in parallel across 256 GPUs. Each task has its own critic, a network that estimates how much reward the robot can still earn. We use proximal policy optimization (PPO) to update the shared controller from all seven tasks. The controller receives no task label.

### The intention token

[intention-33adb0682ea1bf2c.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/intention-33adb0682ea1bf2c.mp4)

0:000:00

In this slow-motion illustration, green dots mark the target positions of the pelvis and ankles at 0.1-second intervals.

The motion token describes how the body moves. The intention token provides additional targets for the hands and body. On stairs, for example, these targets specify where the robot’s feet should land.

Even if the G1 drifts off course, the target footfall stays fixed on the stair. We express the target relative to the robot’s current pelvis position and heading so the controller can adjust the next step.

How the tokens guide the robot

For each of 14 body parts, we sample ten target positions at 0.1-second intervals, from the current frame to 0.9 seconds ahead. The intention encoder compresses these targets into a 32-dimensional token. For manipulation, it can also encode hand trajectories and gripper commands.

On the robot, System 1 predicts both tokens from camera views and body state. System 0 combines them with sensor feedback to update targets for 29 joints at 50 Hz.

Terrain traversal success in simulation

| Training clips | Without global targets | With global targets |
|---|---|---|
| All 39,262 | 97.7% | 99.3% |
| 1,024 long clips | 30.3% | 77.3% |

System 1 · Perceptive policy

## From vision to action

### Architecture

Both System 1 policies plan 80 steps ahead (1.6 seconds). For each step, they predict a motion token and an intention token for System 0, plus a command for each gripper.

Flow matching. GR00T 2 Lightning uses a 2-billion-parameter Cosmos Predict 2.5 transformer. For a task like opening a drawer, the model jointly predicts how the robot will move and what its cameras will see.

Grouped autoregression. Qwen3.5-9B predicts 20 steps of motion and both gripper commands in each pass. Each group builds on the last, so four passes complete the plan.

In the video, Qwen generates a dance from a text prompt, guides the G1 to pick up a marked object and answers a question about how to pass an obstacle.

[arch-groot-c07dd42b3abb618d.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/arch-groot-c07dd42b3abb618d.mp4)

0:000:00

[arch-qwen-d77652b033096117.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/hq/arch-qwen-d77652b033096117.mp4)

0:000:00

### Interface

The instruction tells System 1 what to do. A visual target marks a point in the robot’s head-camera image.

For pickup, select a point on the object. For placement, select the spot where the robot should set it down. TAPNext++ tracks the point as the robot moves. A wrist camera keeps the grasp in view when the hand blocks the head camera.

One visual target on a handle can guide two different actions. The instruction tells the robot whether to pull the drawer open or push it shut.

TAPNext++ tracks the handle in the head-camera image. System 1 combines that view with wrist-camera images and the robot’s body state to plan the reach.

To navigate, select a destination in the head-camera image. The destination stays fixed in the room while the crosshair follows it across the image.

System 1 uses color and stereo images to find a path around obstacles. The operator can select a new point as the route comes into view.

The prompt tells the robot to go up or down the stairs. A crosshair fixed at the top center of the head-camera image cues it to move forward.

System 1 uses the height and edge of each step to decide how high to lift the foot and where to land. The operator doesn’t have to mark each step.

For Text to Motion, the goal is a sentence. It can describe a gait, a gesture or a sequence of movements, such as stepping forward and lowering into a lunge.

Both System 1 policies combine the instruction with the robot’s three most recent body states. They plan 1.6 seconds of motion at a time without camera images.

With interactive control, an operator can steer the robot while a prompt sets the style of movement. Here the G1 turns with its arms raised, then switches to high knees.

System 1 combines the prompt with a waypoint and velocity from the joystick. The operator can also specify a target pose independently of the direction of travel.

[egopair-7523200034a408b0.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/egopair-7523200034a408b0.mp4)

0:000:00

Prompt:pick up the object

We added the crosshair to show where to grasp the snack and where to set it down. The edit skips 42 seconds of walking.

[ego-door-e37046df32e8a934.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/ego-door-e37046df32e8a934.mp4)

0:000:00

Prompt:open the target

We added the crosshair to follow the handle. The arrow points down when the handle leaves the frame. The edit skips the snack transfer.

[ego-nav-e6e7315173bf6306.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/ego-nav-e6e7315173bf6306.mp4)

0:000:00

Prompt:go to the target

As the robot carries the snack to the table, the crosshair marks the next waypoint on the floor. We reconstructed the waypoints from the footage.

[ego-terrain-628f37cb5c2ed3c3.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/ego-terrain-628f37cb5c2ed3c3.mp4)

0:000:00

Prompt:go up the stairs

Both cameras show the same climb. We added the fixed crosshair to illustrate the policy’s forward cue.

Prompt

[motion-prompts-26590c6376d541b1.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/motion-prompts-26590c6376d541b1.mp4)

0:000:00

Prompt

[steering-9f7b22816678e4e2.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/hq/steering-9f7b22816678e4e2.mp4)

0:000:00

We matched the prompts to the recorded movements. The typing illustrates when the style changes.

### RL post-training

We post-train System 1 in simulation using group relative policy optimization (GRPO), keeping System 0 fixed. Starting from the same initial state and goal, the robot tries different ways to complete the task. We compare each rollout’s final reward with the group average to reinforce behaviors that lead to better outcomes.

GRPO. For the autoregressive policy, we update the model using the log probabilities of the action tokens for the steps the robot executed.

Flow-GRPO. For the flow-matching policy, we score each denoising step as the model turns noise into an action plan. We exclude unexecuted actions only at the final step.

[flow-grpo-e9045cbb616824eb.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/hq/flow-grpo-e9045cbb616824eb.mp4)

0:000:00

We scheduled 2,073,600 simulated rollouts for Flow-GRPO training.

Flow-matching policy · Simulation

| Task | Before GRPO | After GRPO |
|---|---|---|
| Placement | 77.7% | 96.1% |
| Pickup | 82.7% | 86.8% |
| Navigation | 99.1% | 99.9% |
| Standard stairs | 99.3% | 99.8% |
| Wide stairs, curved stairs and curbs | 78.5% | 90.9% |

System 2

## Agentic control

System 2 breaks a request into steps and gives System 1 a skill and a target for each step. Astra and Skydive use the same perceptive policy and whole-body controller. Both videos play at 3× speed.

[api-delivery-82fbd9f6b46c1036.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/hq/api-delivery-82fbd9f6b46c1036.mp4)

0:000:00

### Five deliveries from one instruction

GPT-6 Astra directed the G1 through eight navigation segments and five deliveries in one 7.5-minute run. It sent commands to System 1 through an API.

When a sofa blocked the approach to the coffee table, Astra chose a waypoint beside it. For the last delivery, the robot opened a cabinet, picked up a bottle from the counter and put it inside.

[gui-sort-5bccefdb4f2aeeb9.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/hq/gui-sort-5bccefdb4f2aeeb9.mp4)

0:000:00

### Sorting toys, fruit and trash

Skydive used the same interface as a human operator. At each step, it chose a skill and marked the target in the camera view.

The instruction named three categories and their destinations. In one 7.7-minute run, the robot sorted all six objects, putting toys on the bed, fruit on the round table and trash in the bin.

393 of 489 clips

## Capabilities

Page 1 of 17Page 2 of 17Page 3 of 17Page 4 of 17Page 5 of 17Page 6 of 17Page 7 of 17Page 8 of 17Page 9 of 17Page 10 of 17Page 11 of 17Page 12 of 17Page 13 of 17Page 14 of 17Page 15 of 17Page 16 of 17Page 17 of 17

[preview-candybar-47a32a7cec31c6c0.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/preview-candybar-47a32a7cec31c6c0.mp4)

0:000:00

Prompt:pick up the object

Pick out a candy bar

[view419open-348b28e3c66c8a72.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/view419open-348b28e3c66c8a72.mp4)

0:000:00

Prompt:open the target

Open a cabinet under the sink

[preview-noodlecup-963854b8c3ee88a1.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/preview-noodlecup-963854b8c3ee88a1.mp4)

0:000:00

Prompt:place the object

Set down a noodle cup

[view211close-238256b0d6e12eb3.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/view211close-238256b0d6e12eb3.mp4)

0:000:00

Prompt:close the target

Close a room door

[view245pick-15ddb0b6994b16c5.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/view245pick-15ddb0b6994b16c5.mp4)

0:000:00

Prompt:pick up the object

Lift an item from a table

[take183open-ab2e037ac16e1eef.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/take183open-ab2e037ac16e1eef.mp4)

0:000:00

Prompt:open the target

Open a white drawer

[view298place-c54f3fe694d1568d.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/view298place-c54f3fe694d1568d.mp4)

0:000:00

Prompt:place the object

Place a yellow bowl on a chair

[atom380open-1b42b4f8ce79c26a.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/atom380open-1b42b4f8ce79c26a.mp4)

0:000:00

Prompt:open the target

Open the bottom drawer

[bottomclose-06c7fe95c749aa43.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/bottomclose-06c7fe95c749aa43.mp4)

0:000:00

Prompt:close the target

Close the bottom drawer

[atom078place-c83552a3b0043417.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/atom078place-c83552a3b0043417.mp4)

0:000:00

Prompt:place the object

Put a paper roll in a cupboard

[take704open-3d859feac9324f3b.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/take704open-3d859feac9324f3b.mp4)

0:000:00

Prompt:open the target

Open a door into a room

[atom348open-949ef80aa1b83cdc.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/atom348open-949ef80aa1b83cdc.mp4)

0:000:00

Prompt:open the target

Open a cupboard by the counter

[preview-scrubber-cfff35aec65a1949.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/preview-scrubber-cfff35aec65a1949.mp4)

0:000:00

Prompt:place the object

Drop a scrubber into a basket

[view187open-ec7e3aad37136bef.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/view187open-ec7e3aad37136bef.mp4)

0:000:00

Prompt:open the target

Open a white drawer

[view849pickpatio-b704d72e541a95f0.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/view849pickpatio-b704d72e541a95f0.mp4)

0:000:00

Prompt:pick up the object

Pick up an item from a table

[preview-basketdrawer-7c1f4c08f38eb5d1.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/preview-basketdrawer-7c1f4c08f38eb5d1.mp4)

0:000:00

Prompt:open the target

Open a storage drawer

[atom375open-8e68f8eee722c118.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/atom375open-8e68f8eee722c118.mp4)

0:000:00

Prompt:open the target

Open a middle drawer

[atom004pick-bb5786d785a056fd.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/atom004pick-bb5786d785a056fd.mp4)

0:000:00

Prompt:pick up the object

Take a paper roll from a drawer

[view500open-f37ddbd6a1ef2a8b.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/view500open-f37ddbd6a1ef2a8b.mp4)

0:000:00

Prompt:open the target

Open the drawer below a microwave

[atom004place-b4d23287cddd73d9.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/atom004place-b4d23287cddd73d9.mp4)

0:000:00

Prompt:place the object

Put a roll on the counter

[take491open-142842b674943c49.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/take491open-142842b674943c49.mp4)

0:000:00

Prompt:open the target

Open a cabinet by the microwave

[preview-stapler-b98c420db3ed90b6.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/preview-stapler-b98c420db3ed90b6.mp4)

0:000:00

Prompt:pick up the object

Lift a stapler

[take684open-17571330356652af.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/take684open-17571330356652af.mp4)

0:000:00

Prompt:open the target

Open a white door

[view033open-40eda48ad09359f0.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/view033open-40eda48ad09359f0.mp4)

0:000:00

Prompt:open the target

Open a supply drawer

Page 1 of 17Page 2 of 17Page 3 of 17Page 4 of 17Page 5 of 17Page 6 of 17Page 7 of 17Page 8 of 17Page 9 of 17Page 10 of 17Page 11 of 17Page 12 of 17Page 13 of 17Page 14 of 17Page 15 of 17Page 16 of 17Page 17 of 17

## Results

Real world · Unitree G1

### 94% Tabletop pickup success

We tested 100 objects in each pickup setting. The G1 picked up 94 from a table, 78 from the floor and 87 from ten other locations, including couches and drawers.

Each trial allowed the robot up to two retries without human help.

Success by task

| Task | Trials | Success |
|---|---|---|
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
|---|---|
| Original controller | 86.7% |
| Direct re-encoding | 63.3% |
| Controller 1 · Fitted tokens | 86.7% |
| Controller 2 · Fitted tokens | 96.7% |

Simulation · Pickup and placement before and after GRPO

Flow-GRPO raised pickup success from 82.7% to 86.8% and placement success from 77.7% to 96.1%. Floor and tabletop trials carry equal weight.

For pickup, the robot had to lift the object at least 5 cm and hold it clear of its support for one second. Placement began with the object in hand. We counted stable releases on the intended surface within 30 cm of the target.

Success by task and surface

| Task | Before GRPO | After GRPO |
|---|---|---|
| Pick up · Tabletop | 78.2% | 85.1% |
| Pick up · Floor | 87.3% | 88.5% |
| Place · Tabletop | 88.8% | 95.7% |
| Place · Floor | 66.6% | 96.4% |

Real world · Unitree G1

### 97% Navigation success

The G1 completed 178 of 184 runs in two rooms it had never seen in training. All navigation demonstrations came from simulation.

The robot had to stop within 1.7 m of the target without a major collision or a pause longer than five seconds.

Success by room

| Test setting | Runs | Success |
|---|---|---|
| Room 1 | 40 | 90% |
| Room 2 · Day | 72 | 99% |
| Room 2 · Night | 72 | 99% |

How we scored collisions

A major collision threw the robot off balance, changed its path, damaged a prop or caused a fall. We recorded five major collisions across the 184 runs. Light contacts that left the path unchanged were allowed.

Simulation · Navigation before and after GRPO

We ran each policy twice per route, with no pedestrians present. The 1,024 routes covered 496 doorway crossings and 528 ramp ascents. We used 78 of the 109 scenes during post-training.

Success by route · 2,048 runs per policy

| Route | Before GRPO | After GRPO |
|---|---|---|
| Doorways | 98.49% | 99.90% |
| Ramps | 99.72% | 100.00% |
| All routes | 99.12% | 99.95% |

Real world · Unitree G1

### 97.2% Stairs in the wild

The G1 completed 171 of 176 flights on staircases of varying lengths. Each trial required climbing or descending the entire flight in one attempt.

In the lab, we tested five widths of a four-step staircase. The G1 completed 99 of 100 trials (99%).

Success by flight

| Setting and direction | Completed | Success |
|---|---|---|
| In the wild · Up | 89 / 92 | 96.7% |
| In the wild · Down | 82 / 84 | 97.6% |
| Lab · Up | 49 / 50 | 98.0% |
| Lab · Down | 50 / 50 | 100.0% |

Stricter stair test · Real robot and simulation

Across 50 ascents and 50 descents on the real G1, success under the stricter criteria rose from 88% to 98% after GRPO.

This test also counts unstable landings on descent, sustained heading errors and unintended wall or handrail contact as failures.

Strict success in simulation · 20,480 runs per policy

| Terrain | Before GRPO | After GRPO |
|---|---|---|
| Standard stairs | 75.34% | 88.56% |
| Wide stairs | 76.54% | 84.52% |
| Curved stairs | 63.06% | 72.46% |
| Curbs | 52.54% | 76.46% |
| All terrains | 68.56% | 82.11% |

Simulation · Stair and curb completion before and after GRPO

We trained on up to four steps at a time and tested full ascents and descents. The robot had 30 seconds to finish without falling or backtracking. For half a second, each foot’s last weight-bearing contact had to be within 3 cm of the final surface height.

Completion by terrain

| Terrain | Before GRPO | After GRPO |
|---|---|---|
| Standard stairs | 99.3% | 99.8% |
| Wide stairs | 87.6% | 94.5% |
| Curved stairs | 76.6% | 88.4% |
| Curbs | 71.2% | 89.9% |

Simulation · Interactive control

### 40/40 Successful recoveries

SuperSONIC stood up from all 40 starting poses. SONIC could not get up from any of them. The median time to stand was 4.2 seconds when starting face down and 8.2 seconds when starting face up.

Getting up from the ground

| Starting pose | SONIC | SuperSONIC | Median time |
|---|---|---|---|
| Face down | 0/10 | 10/10 | 4.2 s |
| Face up | 0/10 | 10/10 | 8.2 s |
| Random | 0/20 | 20/20 | 5.5 s |

How closely did the robot follow joystick commands?

Across five forward walking speeds from 0.2 to 1.0 m/s, the average relative speed error was 5% for SuperSONIC and 36% for SONIC. During sidesteps, the robot’s lower legs or feet collided on 12–23% of steps with SuperSONIC and 27–69% with SONIC, depending on the commanded speed.

Simulation · System 0

### 95.2% Motion tracking success

We tested System 0 on 73,076 PHUMA motions held out of training. On completed motions, the average position error across 14 body links was 29.9 mm relative to the robot’s base.

Tracking unfamiliar motions

| Dataset | Motions | Error | Success |
|---|---|---|---|
| PHUMA | 73,076 | 29.9 mm | 95.2% |
| AMASS subset | 21,731 | 24.7 mm | 96.8% |
| LAFAN1 | 823 | 28.4 mm | 88.2% |

How we measured tracking accuracy

We gave System 0 a reference motion without global position targets. A trial succeeded if the controller reached the last frame. We averaged position errors over the frames of completed motions. The AMASS row is a subset of PHUMA. LAFAN1 segments lasted up to 10 seconds.

System 0 on the seven training tasks

We tested each training clip once per mode in simulation. In global mode, the controller also received world-frame targets for 14 body parts. Both modes used reference motions directly, without System 1.

For manipulation, the robot also had to move the object as intended. We added the object and table to the pick-and-place scene only at evaluation time.

Success on training clips

| Task | Local | Global |
|---|---|---|
| Motion tracking | 99.5% | 99.5% |
| Pick and place | 72.5% | 73.1% |
| Terrain traversal | 97.7% | 99.3% |
| Chair sitting | 99.2% | 99.7% |
| Drawer opening | 94.1% | 94.1% |
| Door opening | 100.0% | 100.0% |
| Refrigerator opening | 100.0% | 100.0% |

## Hardware

![SuperSONIC robot descending a staircase](https://nvlabs.github.io/SuperSONIC/media/hw-reference.jpg)

ClosedOpen

![Three-quarter view of the camera, black protective shell and articulated neck on the demo robot](https://nvlabs.github.io/SuperSONIC/media/hw-head-detail.jpg)

Drag to rotate or select a component to inspect itG1 Thor YAM v4 · GEAR head · [Model credits](credits.html)

## App

SuperSONIC makes operating a robot feel like playing a game! We’ll release the tablet app shown here.

[app-floor-7b8ad8bd06a02198.mp4](https://research.nvidia.com/labs/gear/supersonic/videos/web/app-floor-7b8ad8bd06a02198.mp4)

0:000:00

## Authors

- [Zhengyi Luo](https://www.zhengyiluo.com/)†§
- [Jinhyung Park](https://jindapark.github.io/)†
- [Fernando Castañeda](https://scholar.google.com/citations?user=U9WUBC4AAAAJ)†
- [Chenran Li](https://scholar.google.com/citations?user=O_PbKNMAAAAJ)†
- [Qingwei Ben](https://www.qingweiben.com/)†
- [Ye Yuan](https://ye-yuan.com/)†
- [Tingwu Wang](https://tingwuwang.github.io/)†
- Zhenhao Zhou†
- [Xueting Li](https://sunshineatnoon.github.io/)†
- [David Sami](https://www.linkedin.com/in/david-sami-1bb95640)†
- [Jingbo Wang](https://wangjingbo1219.github.io/)†
- [Yu Lei](https://theknight-z.github.io/)*
- [Zi-Ang Cao](https://zi-ang-cao.github.io/)*
- [Zi Wang](https://ziwang1105.github.io/)*
- [Dvij Kalaria](https://dvij542.github.io/)*
- Mengchao Zhang*
- [David Minor](https://www.linkedin.com/in/david-minor-992295a8)*
- [Xianghui Xie](https://xiexh20.github.io/)*
- [Aryan Mangla](https://www.aryanmangla.com/)*
- Hanwen Wang*
- [Tianyi Xie](https://xpandora.github.io/)*
- [Yan Chang](https://www.linkedin.com/in/yanchang1)
- [Yuchen Deng](https://developer.nvidia.com/blog/author/yuchendeng/)
- [Fengyuan Hu](https://research.nvidia.com/person/fengyuan-hu)
- [Umar Iqbal](https://www.umariqbal.info/)
- [Eugene Jeong](https://www.linkedin.com/in/eugene-ilyoung-jeong-831b074)
- Jan Kautz
- [Yitang Li](https://liyitang22.github.io/)
- [Edy Lim](https://www.linkedin.com/in/edysusantolim)
- Chirag Majithia
- [Soha Pouya](https://www.linkedin.com/in/sohapouya)
- Yun Qian
- [Guanzhi Wang](https://guanzhi.me/)
- [Jing Wang](https://research.nvidia.com/person/jing-wang)
- [Haoyang Weng](https://haoyangweng.pages.dev/)
- Sam Wu
- [Mengda Xu](https://mengdaxu.github.io/)
- [Shenli Yuan](https://yuanshenli.com/about.html)
- [Simon Yuen](https://www.linkedin.com/in/simon-yuen-68ba851)
- [Ruijie Zheng](https://ruijiezheng.com/)
- [Linxi “Jim” Fan](https://jimfan.me/)‡
- [Yuke Zhu](https://yukezhu.me/)‡

† Equal Contribution* Core Contributors§ Project Lead‡ Equal Advising

![NVIDIA](https://nvlabs.github.io/SuperSONIC/media/nvidia.png)

Prompt

## Dataset breakdown

### System 0 · Whole-body motion

| Task group | Clips | Hours |
|---|---|---|
| Motion tracking | 789,189 | 1,882.9 |
| Terrain traversal | 39,262 | 108.1 |
| Pick and place | 611,128 | 1,331.4 |
| Scene interaction | 2,894 | 5.43 |
| Total motion | 1,442,473 | ≈ 3,328 |

Scene interaction groups four of the seven training tasks. It covers sitting on a chair (4.2 h) and opening drawers (0.45 h), office doors (0.40 h) and refrigerators (0.38 h).

Motion tracking includes 650 hours of BONES motion capture and 363.4 hours of teleoperated G1 pickups. Pick and place includes 305,564 clips and their mirrored copies.

### System 1 · Perceptive policy

Real-world teleoperation1,467.5 h

Operators guide the G1 with a VR headset and handheld controllers. We align the camera views, robot states and commands at 50 Hz. A vision-language model divides these demonstrations into individual skills.

Of the 1,467.5 hours of real data, pick and place accounts for 1,257.4 hours across 440,234 episodes, including mirrored copies. System 1 also trains on 68,214 open and close episodes.

Simulation

| Task | Episodes | Hours |
|---|---|---|
| Pick and place | 1,531,465 | 5,425.9 |
| Terrain traversal | 1,260,000 | 1,813.0 |
| Navigation | 556,094 | 1,589.0 |
| Simulation total | 3,347,559 | 8,827.9 |

Each visual replay counts as one episode. We generated simulated grasps from 6,463 floor pickups and 14,197 tabletop pickups. We rendered each of the 84,000 terrain trajectories 15 times.

## Steering a simulated jog

Language instruction“A person jogs forward at a steady pace”

Joystick · Forward speed

1.0 m/s1.5 m/s

Robot state

t − 2t − 1t

System 1Flow matching

80 motion tokens

With a target speed of 1.0 m/s, the robot averaged 0.97 m/s over the final 3 seconds.

## Flow-matching policy

![Frozen video and text encoders supply camera and instruction tokens to a Cosmos transformer. With three robot states and 80 noisy action steps, it predicts future video features and a 1.6-second plan. Each step has 64 motion values, 32 intention values and two gripper widths. The controller produces joint targets at 50 Hz.](https://nvlabs.github.io/SuperSONIC/media/policy-architecture.png)
