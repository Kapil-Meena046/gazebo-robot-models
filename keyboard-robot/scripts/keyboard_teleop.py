#!/usr/bin/env python3
"""Keyboard teleoperation for a Gazebo robot using ROS 2.

Keys: W forward, S backward, A left, D right, Space stop, Q quit.
Publishes geometry_msgs/Twist on /cmd_vel.
"""
import sys
import termios
import tty

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node

KEY_BINDINGS = {
    "w": (0.3, 0.0),
    "s": (-0.3, 0.0),
    "a": (0.0, 0.8),
    "d": (0.0, -0.8),
    " ": (0.0, 0.0),
}


def read_key():
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        return sys.stdin.read(1)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old)


class KeyboardTeleop(Node):
    def __init__(self):
        super().__init__("keyboard_teleop")
        self.publisher = self.create_publisher(Twist, "cmd_vel", 10)
        self.get_logger().info("Drive with W/A/S/D, Space to stop, Q to quit.")

    def send(self, linear, angular):
        msg = Twist()
        msg.linear.x = linear
        msg.angular.z = angular
        self.publisher.publish(msg)


def main():
    rclpy.init()
    node = KeyboardTeleop()
    try:
        while rclpy.ok():
            key = read_key().lower()
            if key == "q":
                break
            if key in KEY_BINDINGS:
                linear, angular = KEY_BINDINGS[key]
                node.send(linear, angular)
    finally:
        node.send(0.0, 0.0)
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
