# ROS 2 Gazebo Keyboard Robot 🤖

A keyboard-controlled robot car simulated in **Gazebo**, built while learning robotics from zero on Ubuntu.

## What this project does
- Loads a simple wheeled robot model (SDF) in Gazebo
- Drives the robot with keyboard keys (W/A/S/D)
- Publishes velocity commands on the `/cmd_vel` topic using ROS 2

## Project structure
```
ros2-gazebo-keyboard-robot/
├── models/
│   └── keyboard_robot/
│       └── model.sdf        # Robot model (chassis + wheels)
├── scripts/
│   └── keyboard_teleop.py   # ROS 2 keyboard teleoperation node
└── README.md
```

## How to run (Gazebo Classic + ROS 2)

> Note: just inserting the model into Gazebo will not connect ROS 2. Start Gazebo through ROS 2 as below.

**Terminal 1 — start Gazebo with ROS 2**
```bash
source /opt/ros/$ROS_DISTRO/setup.bash
ros2 launch gazebo_ros gazebo.launch.py
```
If `$ROS_DISTRO` is empty, replace it with your version (for example `humble` or `jazzy`).

**Terminal 2 — spawn the robot**
From the cloned `gazebo-robot-models` folder:
```bash
source /opt/ros/$ROS_DISTRO/setup.bash
ros2 run gazebo_ros spawn_entity.py -entity keyboard_robot -file keyboard-robot/models/keyboard_robot/model.sdf
```

**Terminal 3 — drive with keys**
```bash
source /opt/ros/$ROS_DISTRO/setup.bash
python3 keyboard-robot/scripts/keyboard_teleop.py
```
Drive with **W** (forward), **S** (backward), **A** (left), **D** (right), **Space** (stop), **Q** (quit). Keep this terminal selected while pressing keys.

### Troubleshooting
If the robot does not move, check your versions:
```bash
ros2 pkg list | grep gazebo_ros
gazebo --version
```
New Gazebo (`gz sim`) uses a different plugin system from Gazebo Classic.

## Tools used
ROS 2 · Gazebo · SDF · Python · Ubuntu/Linux

## What I learned
- Describing a robot with SDF (links, joints, wheels)
- ROS 2 topics and publishing `geometry_msgs/Twist` velocity commands
- Simulation-first workflow before real hardware

## Author
Kapil Meena — ECE graduate learning robotics from zero.
YouTube: [@KapilMeena-k8t3u](https://www.youtube.com/@KapilMeena-k8t3u)
