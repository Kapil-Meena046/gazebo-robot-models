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

## How to run
1. Install ROS 2 and Gazebo on Ubuntu.
2. Launch Gazebo and insert the model from `keyboard-robot/models/keyboard_robot/model.sdf`.
3. Run the teleoperation node:
   ```bash
   python3 keyboard-robot/scripts/keyboard_teleop.py
   ```
4. Drive with **W** (forward), **S** (backward), **A** (left), **D** (right), **Space** (stop).

## Tools used
ROS 2 · Gazebo · SDF · Python · Ubuntu/Linux

## What I learned
- Describing a robot with SDF (links, joints, wheels)
- ROS 2 topics and publishing `geometry_msgs/Twist` velocity commands
- Simulation-first workflow before real hardware

## Author
Kapil Meena — ECE graduate learning robotics from zero.
YouTube: [@KapilMeena-k8t3u](https://www.youtube.com/@KapilMeena-k8t3u)
