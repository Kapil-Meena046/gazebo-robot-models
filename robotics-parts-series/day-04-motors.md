# Day 4: Motors — How a Robot Moves

A motor changes electrical energy into movement. Choosing the right motor
depends on what the robot has to do.

## DC motor
- Spins continuously when power is applied.
- Speed changes with voltage; direction changes by reversing polarity.
- Good for wheels and simple movement.
- Needs a motor driver (for example L298N) because a microcontroller pin
  cannot supply enough current.

## Servo motor
- Moves to a fixed angle, commonly 0–180 degrees, and holds that position.
- Controlled by a PWM signal: the pulse width sets the angle.
- Good for a robotic arm joint, a gripper, or steering.
- Torque is limited, so check the load before choosing one.

## Stepper motor
- Moves in small fixed steps, so position can be controlled without a
  position sensor.
- Good for precise movement, like a 3D printer axis or a camera slider.
- Slower than a DC motor and needs a stepper driver.

## How to choose
1. Wheels that only need to spin: DC motor.
2. A joint that must hold an angle: servo motor.
3. Exact, repeatable steps: stepper motor.
4. Always check torque, speed (RPM), voltage, and current together —
   a fast motor with low torque will stall under load.

## Simple example
For a small line-tracking car, two DC motors with wheels and one driver
board are enough. For a robotic arm, one servo per joint keeps control
simple.
