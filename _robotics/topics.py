"""Robotics foundation pages (served at /learn/robotics/<slug>/). Edit here, then: python3 _robotics/build.py"""

TOPICS = [
    dict(slug="robot-basics", title="Robot basics: sense, think, act",
         summary="The parts of every robot, how it moves, and how a controller keeps it on target.",
         body="""
## The idea

A robot is a machine that senses its surroundings, decides what to do, and acts on the world, in a loop that never stops. Every robot, from a vacuum cleaner to a factory arm, is some version of this loop.

| Stage | What it does | Typical parts |
|---|---|---|
| Sense | Measures the world and the robot's own state | Cameras, lidar, microphones, encoders, force sensors, IMU |
| Think | Turns measurements into decisions | Computer, software, planning and control algorithms, AI models |
| Act | Changes the world | Motors, wheels, legs, grippers, speakers |

## The body

- **Actuators** make motion. Electric motors are the default; servos add position feedback, steppers move in fixed steps, hydraulics give great force, pneumatics give cheap and light grippers.
- **Links and joints** form the structure. A joint can rotate or slide. The number of independent motions is the **degrees of freedom (DOF)**. A free object in space has six: three positions and three rotations. A typical industrial arm has six joints so it can place a tool anywhere in reach, facing any direction.
- **Mobile bases** include wheeled (simple, efficient), tracked (rough ground), legged (stairs, steps, but hard to control) and flying.
- **Power** is usually a battery. Energy is often the limit: motors, computing and sensors all drain it.

## Where am I? Frames and kinematics

Every part has its own coordinate **frame**: the world, the robot's base, each joint, the camera. Robotics is constant translation between frames.

- **Forward kinematics:** given the joint angles, where is the hand? A straight calculation.
- **Inverse kinematics:** given where the hand should be, which joint angles do it? Harder: there may be none, one or many solutions.

## Control: staying on target

A **controller** compares what you wanted with what you measured, and corrects. The workhorse is the **PID controller**:

| Term | Reacts to | Effect |
|---|---|---|
| P (proportional) | The current error | Pushes toward the target; too much overshoots |
| I (integral) | Error built up over time | Removes steady offset; too much oscillates |
| D (derivative) | How fast the error changes | Damps overshoot; amplifies noise |

Tuning a PID loop is a practical skill: raise P until it responds briskly, add D to settle it, add a little I to remove drift.

## Planning

Planning decides *what path* to follow. **Path planning** finds a collision-free route (grid searches such as A*, or sampling methods such as RRT). **Motion planning** adds the robot's shape and limits. **Task planning** sequences goals, such as pick up, move, place.

## Safety first

Robots hurt people through force, speed and surprise. Add an emergency stop that cuts power in hardware, speed and force limits, safe zones, and sensors that detect a person. Test new behaviour in [simulation](/learn/robotics/simulation/) before real hardware.

## Check yourself

- Why does a robot with five joints often fail to reach arbitrary tool positions that a six-joint arm reaches?
- What goes wrong with a PID controller whose D term is too high on a noisy sensor?
- Which frame is a camera's measurement given in, and what must you know to use it in the world frame?
"""),

    dict(slug="perception", title="Perception: how a robot sees the world",
         summary="Cameras, lidar, depth and inertial sensors, and how they are combined into a map and a location.",
         body="""
## The idea

Perception turns raw sensor signals into things the robot can act on: where objects are, where free space is, and where the robot itself is. Sensors are noisy and each has blind spots, so good perception combines several.

## The sensors

| Sensor | Gives | Strength | Weakness |
|---|---|---|---|
| Camera (RGB) | Colour images | Cheap, rich detail, works with deep learning | No direct depth; struggles in dark or glare |
| Stereo or depth camera | Image plus distance | Depth at close range | Range and sunlight limits |
| Lidar | Accurate 3D distances from laser pulses | Precise, works in dark | Costly, sparse, trouble with glass and rain |
| Radar | Range and speed, even in fog | Robust to weather | Coarse detail |
| Ultrasonic | Short-range distance | Very cheap | Narrow and slow |
| IMU | Acceleration and rotation rate | Fast, small | Drifts over time |
| Wheel encoders | Wheel turns | Simple odometry | Slips on loose ground |
| GPS | Global position | Absolute fix outdoors | Poor indoors, metres of error unless corrected |
| Force and touch | Contact and grip | Essential for manipulation | Only at the point of contact |

## From pixels to meaning

- **Detection:** which objects are where (boxes around cars, people, parts).
- **Segmentation:** label every pixel or point (road, wall, person).
- **Pose estimation:** the position and orientation of an object or a human.
- **Tracking:** following the same object across frames.
- **Depth estimation:** distances from stereo or, with learning, from a single image.

Deep neural networks now do most of this on images. They need training data that matches the real conditions; see [simulation](/learn/robotics/simulation/) for generating data, and [video, edge and IoT AI](/learn/edge-video-ai/) for running models on small devices.

## Sensor fusion

Combine sensors so each covers the others' weaknesses. The classic example: the IMU is fast but drifts, GPS is slow but absolute, so a **Kalman filter** (or its relatives) blends them into one smooth, bounded estimate. The same idea joins camera and lidar to get both rich labels and accurate distance.

## Localisation and mapping (SLAM)

A robot that does not know where it is cannot navigate. **SLAM** (simultaneous localisation and mapping) builds a map while working out where the robot is in it. Visual SLAM uses cameras, lidar SLAM uses laser scans; both match what they see against what they remember and correct drift when they recognise a place (a **loop closure**). Outputs are an **occupancy grid** (free, occupied, unknown cells) or a feature map, used for navigation.

## Practical matters

- **Calibration.** Know each camera's lens and each sensor's position on the robot. Small errors here become large errors in the world.
- **Time sync.** Measurements must be stamped on one clock, or fusion mixes the past with the present.
- **Latency.** A decision based on a 200 ms old picture is a decision about the past; budget the delay.
- **Failure handling.** What does the robot do when a sensor drops out or reports nonsense? Plan for it.

## Check yourself

- Why is an IMU alone not enough to know position over several minutes?
- Which two sensors would you pair for an outdoor delivery robot, and why?
- What is a loop closure and why does it help?
"""),

    dict(slug="simulation", title="Simulation: practise safely, then transfer",
         summary="Simulators, digital twins, synthetic data, and closing the gap between the virtual and the real robot.",
         body="""
## The idea

A simulator is a program that imitates physics and sensors, so a robot's software can run against a virtual world. It is cheaper, faster, safer and more repeatable than hardware. You can crash a thousand times, run at ten times real speed, and rerun the same case exactly.

## What it is used for

| Use | Example |
|---|---|
| Develop and debug | Test navigation code before any robot exists |
| Regression testing | Replay hundreds of scenarios on every code change |
| Training by trial and error | Reinforcement learning needs millions of attempts |
| Synthetic data | Generate labelled images with perfect ground truth |
| Digital twin | A live virtual copy of a real robot or factory, used to plan and monitor |
| Safety checks | Try dangerous situations without danger |

## Common simulators

| Tool | Notes |
|---|---|
| Gazebo | Open source, tightly linked with [ROS](/learn/robotics/ros/); good for mobile robots and arms |
| NVIDIA Isaac Sim | Photoreal, GPU-based, strong for perception data and large parallel training |
| MuJoCo | Fast, accurate contact physics; popular in research on control and learning |
| PyBullet | Free, light, easy to start with in Python |
| Webots | Open source, friendly, many ready robot models |
| CARLA | Driving simulator for autonomous vehicles |

## The sim-to-real gap

Models learned in simulation often fail on real hardware, because the simulation is not the world. Friction, motor delay, sensor noise, lighting and wear all differ. The gap shows up as a robot that is perfect on screen and clumsy on the floor.

Ways to shrink it:

- **Domain randomisation.** Vary mass, friction, lighting, textures and delays during training so the model learns what stays true across all of them, and the real world looks like just another variation.
- **System identification.** Measure the real robot and tune the simulator's numbers to match.
- **Add realistic noise** to simulated sensors.
- **Mix real and synthetic data.** A little real data often fixes what a lot of synthetic data misses.
- **Test on hardware early and in small steps,** with a safe fallback.

## Digital twins

A twin is kept in step with the real thing by streaming its sensor data into the model. You can ask "what if" on the twin (what if I speed up the line?) before changing the real system. The cost is keeping the twin accurate, which is real work.

## A sensible workflow

1. Build the robot model and a simple world.
2. Develop the control and [perception](/learn/robotics/perception/) software in simulation.
3. Add noise and randomisation; test many scenarios automatically.
4. Move to the real robot in a safe, small setting.
5. Log real runs, fix the simulator where it was wrong, repeat.

## Check yourself

- Why does training with randomised friction help a robot that will meet unknown floors?
- What can a simulator tell you that a real test cannot, and what can it not tell you?
- What would you measure on the real robot to tune the simulator?
"""),

    dict(slug="ros", title="ROS 2: the plumbing of modern robots",
         summary="Nodes, topics, services and actions: how robot software is split into parts that talk to each other.",
         body="""
## The idea

The Robot Operating System (ROS) is not an operating system. It is a set of libraries, tools and conventions for building robot software as many small programs that exchange messages. ROS 2 is the current generation, designed for real products: it runs on Linux, Windows and macOS, and supports real-time and multi-robot setups.

You write a camera driver once, a navigation stack once, and then reuse them on any robot, because they all speak the same message formats.

## The vocabulary

| Concept | Meaning | Example |
|---|---|---|
| Node | One program doing one job | A lidar driver; a path planner |
| Topic | A named stream of messages; publishers send, subscribers listen | `/scan` carries lidar readings |
| Message | A typed data structure on a topic | `sensor_msgs/LaserScan` |
| Service | Ask a node a question and wait for the answer | "Reset the map" |
| Action | A long task with feedback and cancel | "Navigate to the kitchen", with progress |
| Parameter | A setting a node reads | Maximum speed |
| Launch file | Starts a set of nodes together with settings | Bring up the whole robot |
| `tf2` | Tracks the coordinate [frames](/learn/robotics/robot-basics/) and converts between them | Camera frame to base frame |
| Bag | A recording of topics, replayed later | Debug a failure offline |

## How nodes talk

ROS 2 uses a publish and subscribe model over **DDS**, a data-distribution standard. Nodes find each other automatically on the network, so a camera node on one computer can feed a detector on another. **Quality of Service (QoS)** settings choose between reliable delivery and low latency, which matters when a sensor sends 30 frames a second and a lost frame is better than a late one.

## A minimal example

A node that publishes a message once a second, in Python:

```
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Talker(Node):
    def __init__(self):
        super().__init__("talker")
        self.pub = self.create_publisher(String, "chatter", 10)
        self.create_timer(1.0, self.tick)

    def tick(self):
        msg = String()
        msg.data = "hello robot"
        self.pub.publish(msg)

rclpy.init()
rclpy.spin(Talker())
```

Any other node that subscribes to `chatter` receives each message. That is the whole model; real robots just have dozens of such nodes.

## What comes ready-made

- **Nav2** for navigation: planning, obstacle avoidance and recovery behaviours.
- **MoveIt 2** for arm motion planning and grasping.
- **`ros2_control`** for connecting controllers to real hardware.
- **RViz** for seeing the robot's data, and **Gazebo** for [simulation](/learn/robotics/simulation/).
- Drivers for most cameras, lidars and arms.

## Habits that pay off

- Keep each node small with one clear job.
- Name topics and frames consistently.
- Record bags of every important test.
- Use simulated time and a launch file so a run can be reproduced.
- Treat ROS as plumbing: put heavy logic in plain libraries you can test without ROS.

## Check yourself

- When would you use an action instead of a service?
- Why might a camera topic use a "best effort" QoS?
- What problem does `tf2` solve?
"""),

    dict(slug="drones", title="Drones: flying robots",
         summary="How multirotors fly, what is inside the flight controller, and how autonomy is added safely.",
         body="""
## The idea

A drone is a robot that flies. The common kind is a **multirotor** (usually four rotors, a quadcopter) which hovers and moves by changing the speed of each rotor. Because it is unstable by nature, a computer must correct it hundreds of times a second just to stay level. Everything else, including autonomy, builds on that.

## How a quadcopter moves

- Two rotors spin clockwise, two anticlockwise, so their twisting forces cancel.
- **Climb or descend:** speed all rotors up or down together.
- **Roll and pitch (tilt sideways or forward):** speed up rotors on one side. Tilting produces sideways motion.
- **Yaw (turn):** speed up the pair spinning one way and slow the other pair.

Other types: **fixed-wing** (efficient, long range, cannot hover), **VTOL** (takes off like a multirotor, cruises like a plane) and **helicopters** (rarely used at small scale).

## What is inside

| Part | Job |
|---|---|
| Flight controller | The small computer running the stabilising loop |
| IMU | Gyroscope and accelerometer tell attitude and motion |
| Barometer | Estimates height from air pressure |
| Magnetometer | Compass heading |
| GPS | Position outdoors |
| ESCs and motors | Convert commands to rotor speed |
| Battery | Usually the limit: flights last tens of minutes |
| Radio and telemetry link | Pilot control and data to the ground |
| Companion computer (optional) | A second computer for vision and AI |

The flight controller runs the same kind of [control loops](/learn/robotics/robot-basics/) as any robot, nested: an inner loop for rotation rate, then attitude, then velocity, then position. It blends IMU, barometer and GPS with a filter, as in [perception](/learn/robotics/perception/).

## The software stack

- **PX4** and **ArduPilot** are the main open-source autopilots, running on the flight controller.
- **MAVLink** is the light messaging protocol between the drone and the ground station or companion computer.
- A **companion computer** (a small Linux board) runs [ROS 2](/learn/robotics/ros/), vision and planning, and sends high-level commands such as "go to this point" to the flight controller in **offboard** mode. The flight controller still keeps the drone stable, so a slow or crashed AI program does not make it fall.
- **Ground control software** plans missions as waypoints and shows telemetry.

## Flight modes you will see

Manual or acro (pilot does everything), stabilised or angle, altitude hold, position hold using GPS, mission (follow waypoints), return to launch, and offboard (computer controlled).

## Typical uses

Inspection (roofs, towers, pipelines), mapping and surveying, agriculture, delivery, filming, search and rescue, and security. For many, the value is the data collected, which is where [video and edge AI](/learn/edge-video-ai/) comes in.

## Safety, law and the practical limits

- **Rules differ by country** and often require registration, a licence for some uses, height limits, staying away from airports and people, and keeping the drone in sight. Check your local aviation authority before flying.
- Add a **failsafe**: if the link is lost, return to launch or land. Test it.
- Plan for **battery** with reserve, **wind** and **GPS loss**.
- Test new autonomy in [simulation](/learn/robotics/simulation/) first (PX4 works with Gazebo), then on a small drone in an open, safe place.
- Spinning propellers injure. Never arm with people near, and treat props as blades.

## Check yourself

- Why must the flight controller keep running if the companion computer crashes?
- How does a quadcopter turn without tilting?
- Name three things that should trigger a return to launch.
"""),

    dict(slug="manipulation", title="Manipulation: arms, grippers and grasping",
         summary="How robot arms reach, how grippers hold, and why picking up an unfamiliar object is still hard.",
         body="""
## The idea

Manipulation is a robot changing the world with its hands: picking, placing, pushing, inserting, screwing, pouring. It combines everything in [robot basics](/learn/robotics/robot-basics/) (kinematics and control) with [perception](/learn/robotics/perception/) (finding the object) and contact physics (what happens when you touch it). Contact is what makes it hard.

## The hardware

| Part | Choices | Notes |
|---|---|---|
| Arm | Six or seven joints; articulated, SCARA, delta, gantry | Articulated arms are the general-purpose choice; SCARA and delta are fast for flat pick and place |
| Collaborative arm (cobot) | Force-limited, can work near people | Slower, with built-in safety limits |
| End effector (the "hand") | Two-finger parallel gripper, suction cup, soft gripper, multi-finger hand, tool changer | Most factory work uses a gripper chosen for one part |
| Sensors | Wrist force and torque, tactile skins, cameras on the wrist or fixed | Force sensing lets the robot feel contact |

Suction handles flat, smooth items such as boxes and bags. Parallel grippers handle rigid parts. Soft grippers suit fruit and fragile things. A dexterous multi-finger hand can do more but is costly and hard to control.

## The pick-and-place pipeline

1. **Perceive:** find the object and estimate its position and orientation (its **pose**), often from a depth camera.
2. **Choose a grasp:** pick where and how to hold it.
3. **Plan the motion:** use inverse kinematics and a motion planner (for example MoveIt in [ROS 2](/learn/robotics/ros/)) to move without hitting anything.
4. **Execute:** approach, close the gripper, check it holds (gripper width or force), lift.
5. **Place and verify:** move to the target, release, confirm the result.

## Grasping

A good grasp resists the object's weight and any pushes. Two views:

- **Analytic:** if the object's shape is known, compute contact points that balance forces, such as the friction cone, so the object cannot slip.
- **Learned:** a neural network looks at a depth image or point cloud and scores candidate grasps, working even on objects it has never seen. This is how bin-picking of mixed items works in warehouses.

## Force and compliance

Pure position control is stiff: if the target is 2 mm off, something breaks. **Compliance** lets the arm give way. **Impedance control** makes the arm behave like a spring and damper, so inserting a peg in a hole becomes a gentle search guided by force readings. This is the difference between a robot that crushes the part and one that fits it.

## What stays hard

| Challenge | Why |
|---|---|
| Unknown or deformable objects | Cloth, cables and food change shape as you hold them |
| Clutter | Objects hide and block each other |
| Transparent or shiny things | Depth sensors fail |
| Precision | Millimetre errors from calibration, wear and sensor noise |
| Dexterity | Moving an object around inside the hand |
| Speed and reliability | A lab demo works 90% of the time; a line needs 99.9% |

## Practical advice

Constrain the problem: fixtures, trays and consistent lighting turn an impossible task into an easy one. Calibrate the camera to the arm (hand-eye calibration) before anything else. Always add a check that the grasp worked, and a recovery when it did not. Rehearse in [simulation](/learn/robotics/simulation/), then test slowly with the speed limit low.

## Check yourself

- Why does a stiff position-controlled arm struggle to insert a part with tight tolerance?
- Which gripper would you choose for flat cardboard boxes, and which for a ripe tomato?
- What is hand-eye calibration, and what goes wrong without it?
"""),

    dict(slug="navigation", title="Navigation: getting from here to there",
         summary="Localising, mapping, planning a route and driving it without hitting anything.",
         body="""
## The idea

Navigation answers three questions in a loop: **Where am I? Where do I want to go? How do I get there safely?** It is the core of mobile robots such as warehouse carts, delivery robots, robot vacuums and self-driving vehicles. It builds directly on [perception](/learn/robotics/perception/): localisation and mapping come from sensors.

## The stack

| Layer | Question | Typical methods |
|---|---|---|
| Localisation | Where am I on the map? | Wheel odometry and IMU, lidar or visual matching, particle filters, GPS outdoors |
| Mapping | What is around me? | SLAM building an occupancy grid, or a ready map |
| Global planner | What is the overall route? | A*, Dijkstra, or sampling methods on the map |
| Local planner | How do I move right now? | Dynamic window approach, model predictive control, timed elastic band |
| Controller | How do I turn the plan into wheel speeds? | Path-following control |
| Recovery | What if I am stuck? | Back up, spin, clear the map, ask for help |

The global planner finds a route on a known map. The local planner follows it while reacting to what the sensors see now: a person stepping out, a box left in the aisle.

## Maps

- **Occupancy grid:** cells marked free, occupied or unknown. Simple and widely used.
- **Costmap:** the grid plus a cost near obstacles, so the planner keeps a safe distance. The robot's footprint is inflated so it treats itself as a point.
- **Topological map:** a graph of places (rooms, junctions) joined by routes; good for large areas.
- **Semantic map:** labels like "kitchen" or "charging station", so commands can be in human terms.

## Localisation

Wheel odometry drifts, so the robot corrects it by comparing its scan with the map. **Monte Carlo localisation** keeps many guesses (particles) of the pose and keeps the ones that match the scan. The **kidnapped robot** problem, being moved without knowing it, tests whether a system can recover.

## Planning for different robots

- **Differential drive** robots turn on the spot, so planning is easy.
- **Car-like** robots cannot turn in place and need smooth, feasible curves.
- **Legged and flying** robots add three dimensions and balance.
- **Multi-robot** fleets add traffic rules, deadlock avoidance and shared maps.

## What goes wrong

| Problem | Cause | Remedy |
|---|---|---|
| Robot gets lost | Long featureless corridors, glass walls, changed furniture | Add landmarks, fuse more sensors, update the map |
| Oscillates or freezes | Planner conflicts, narrow gaps, crowds | Tune costmap inflation, add recovery behaviours, slow down |
| Collides with the unseen | Blind spots, low obstacles, drop-offs | Add bumpers, cliff sensors and speed limits near people |
| Drift on slippery floors | Wheel slip | Use lidar and IMU, not only wheel counts |

## In practice

In ROS 2, the Nav2 stack provides localisation, global and local planners, costmaps and recovery behaviours, tuned by parameters; see [ROS 2](/learn/robotics/ros/). Test in [simulation](/learn/robotics/simulation/) with obstacles that appear suddenly, then in the real space at low speed. Always keep an emergency stop and a speed limit, and define what the robot does when it cannot find a path: stop, wait, retry, or call for help.

## Check yourself

- Why do you need both a global planner and a local planner?
- What does inflating the obstacles in a costmap do?
- How would a robot recover if it were picked up and moved?
"""),

    dict(slug="reinforcement-learning", title="Reinforcement learning for robots",
         summary="Learning behaviour by trial and reward: how it works, why simulation matters, and where it still struggles.",
         body="""
## The idea

In reinforcement learning (RL), an **agent** tries actions in an **environment**, receives a **reward** (a number saying how well it is doing), and gradually learns a **policy**: a rule for choosing the action in each situation. Nobody programs the behaviour; the agent finds it. This suits tasks that are hard to write by hand, such as walking on rough ground or in-hand object rotation.

## The loop

1. The robot observes its state (joint angles, camera features, velocities).
2. The policy, usually a neural network, picks an action (motor targets).
3. The world changes; the robot receives a reward.
4. The learning algorithm adjusts the policy to earn more reward over time.

| Term | Meaning in a robot |
|---|---|
| State or observation | Sensor readings plus the robot's own state |
| Action | Torques, joint positions or velocity commands |
| Reward | A score: distance walked, object placed, minus energy used or falls |
| Episode | One attempt, from start until success, failure or time out |
| Policy | The learned mapping from observation to action |

## Why robots use simulation

RL needs huge numbers of attempts: millions or billions of steps. A real robot would take years and break itself. So training happens in [simulation](/learn/robotics/simulation/), often with thousands of copies running in parallel on a GPU, and the learned policy is then transferred to hardware. The gap between simulated and real physics is the main risk, handled with domain randomisation and careful testing.

## Main method families

| Family | Idea | Examples |
|---|---|---|
| Policy gradient / actor-critic | Nudge the policy toward actions that earned more reward | PPO (very common for robot locomotion), SAC |
| Value-based | Learn how good each action is | DQN (mostly discrete actions) |
| Model-based | Learn a model of the world, plan inside it | Dreamer-style methods; more sample efficient |
| Imitation learning | Copy demonstrations from a human | Behaviour cloning, diffusion policies |
| Offline RL | Learn from a fixed dataset, no new trials | Useful when real trials are costly |

**Imitation learning** is often the practical starting point for manipulation: teleoperate the robot to show the task, train a policy to copy it, then improve with RL. Large "foundation" models trained on many robots' data are pushing this further.

## Designing the reward

The reward is the hardest design step. If you reward only the final goal, the agent may never find it (**sparse reward**). If you add hints, it may exploit them (**reward hacking**): a robot rewarded for moving forward might learn to fall forward repeatedly. Good practice:

- Start simple, watch what the agent really does, and fix loopholes.
- Add penalties for energy, jerky motion and joint limits.
- Use curriculum learning: easy versions first, harder later.

## Where it works and where it struggles

| Works well | Still hard |
|---|---|
| Legged locomotion over rough terrain | Learning on real hardware without breaking it |
| Drone racing and agile flight | Guarantees: proving the policy is always safe |
| Dexterous in-hand rotation (in simulation, then transferred) | Long tasks with many steps |
| Games and simulated control | Explaining why a policy acted as it did |

## Safety and engineering habits

A learned policy can behave strangely outside its training. Wrap it with a **safety layer**: hard limits on speed, torque and position, plus a fallback controller and an emergency stop. Log everything, evaluate on many randomised scenarios, and compare against a simple hand-written baseline: if a PID or a planner does the job, use it.

## Check yourself

- Why is a sparse reward a problem, and how can you help the agent?
- What is reward hacking? Give an example.
- Why train in simulation, and what is the main risk when you transfer?
"""),
]
