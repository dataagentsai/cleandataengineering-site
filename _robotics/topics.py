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
]
