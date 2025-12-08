# Copyright 2011 Brown University Robotics.
# Copyright 2017 Open Source Robotics Foundation, Inc.
# All rights reserved.
#
# Software License Agreement (BSD License 2.0)
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions
# are met:
#
#  * Redistributions of source code must retain the above copyright
#    notice, this list of conditions and the following disclaimer.
#  * Redistributions in binary form must reproduce the above
#    copyright notice, this list of conditions and the following
#    disclaimer in the documentation and/or other materials provided
#    with the distribution.
#  * Neither the name of the Willow Garage nor the names of its
#    contributors may be used to endorse or promote products derived
#    from this software without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
# "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
# LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS
# FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE
# COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT,
# INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING,
# BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
# LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
# CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT
# LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN
# ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
# POSSIBILITY OF SUCH DAMAGE.

# Created on behalf of the ROS 2 Tutorials package
# by Esteban Peregrina <

import sys
import threading

import geometry_msgs.msg
import rcl_interfaces.msg
import rclpy
from rclpy.node import Node

if sys.platform == 'win32':
    import msvcrt
else:
    import termios
    import tty

from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint

msg = """
This node takes keypresses from the keyboard and publishes them
as JointTrajectory messages to control the LeRobot so101 arm and gripper. 
It works best on FR layout keyboards.
---------------------------
Joint 1: a/q
Joint 2: z/s
Joint 3: e/d
Joint 4: r/f
Joint 5: t/g
Gripper open/close: o/p

x to quit
"""
# Key bindings for arm and gripper control (key: [joint1, joint2, joint3, joint4, joint5, gripper])
moveBindings = {
    'a': ( 0.1, 0, 0, 0, 0, 0),
    'q': (-0.1, 0, 0, 0, 0, 0),
    'z': ( 0, 0.1, 0, 0, 0, 0),
    's': ( 0,-0.1, 0, 0, 0, 0),
    'e': ( 0, 0, 0.1, 0, 0, 0),
    'd': ( 0, 0,-0.1, 0, 0, 0),
    'r': ( 0, 0, 0, 0.1, 0, 0),
    'f': ( 0, 0, 0,-0.1, 0, 0),
    't': ( 0, 0, 0, 0, 0.1, 0),
    'g': ( 0, 0, 0, 0,-0.1, 0),
    'o': ( 0, 0, 0, 0, 0, 0.05),
    'p': ( 0, 0, 0, 0, 0,-0.05)
}

class TeleopNode(Node):
    def __init__(self):
        super().__init__('teleop_lerobot')

        # Arm publisher
        self.arm_pub = self.create_publisher(
            JointTrajectory,
            '/arm_controller/joint_trajectory',
            10
        )

        # Gripper publisher
        self.gripper_pub = self.create_publisher(
            JointTrajectory,
            '/gripper_controller/joint_trajectory',
            10
        )

        # Joint names
        self.arm_joints = ["1","2","3","4","5"]
        self.gripper_joint = ["6"]

        # Initial positions
        self.arm_positions = [0.0]*5
        self.gripper_position = [0.0]

    # Publish the full arm trajectory
    def send_arm_command(self):
        msg = JointTrajectory() # Message is a trajectory (list of points to follow over time)
        msg.joint_names = self.arm_joints # ["1","2","3","4","5"]
        
        # Create a single trajectory point 
        # It's a snapshot of the desired position at a given time
        # Expressed in term of joint positions 
        point = JointTrajectoryPoint()
        
        point.positions = self.arm_positions # Desired joint positions
        
        # Set time to reach all joint positions
        point.time_from_start.sec = 0
        point.time_from_start.nanosec = 200*1000000  # 200ms
        
        msg.points.append(point) # Append the point to the trajectory
        self.arm_pub.publish(msg)

    # Publish the gripper trajectory
    def send_gripper_command(self):
        msg = JointTrajectory()
        msg.joint_names = self.gripper_joint
        point = JointTrajectoryPoint()
        point.positions = self.gripper_position
        point.time_from_start.sec = 0
        point.time_from_start.nanosec = 200*1000000
        msg.points.append(point)
        self.gripper_pub.publish(msg)

def getKey(settings):
    if sys.platform == 'win32':
        # getwch() returns a string on Windows
        key = msvcrt.getwch()
    else:
        tty.setraw(sys.stdin.fileno())
        # sys.stdin.read() returns a string on Linux
        key = sys.stdin.read(1)
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)
    return key


def saveTerminalSettings():
    if sys.platform == 'win32':
        return None
    return termios.tcgetattr(sys.stdin)


def restoreTerminalSettings(old_settings):
    if sys.platform == 'win32':
        return
    termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)


def main():
    settings = saveTerminalSettings()

    # Initialize ROS 2
    rclpy.init()
    node = TeleopNode()

    # Start spinning in a separate thread
    spinner = threading.Thread(target=rclpy.spin, args=(node,))
    spinner.start()


    try:
        print(msg)
        while rclpy.ok():
            key = getKey(settings)

            if key == 'x' or key == '\x03':
                break

            if key in moveBindings:
                deltas = moveBindings[key]
                # Update arm and gripper positions (update the attributes of the node instance)
                for i in range(5):
                    node.arm_positions[i] += deltas[i]
                node.gripper_position[0] += deltas[5]

                # Show current positions
                arm_str = ' '.join([f"{j}:{p:.2f}" for j,p in zip(node.arm_joints,node.arm_positions)]) # Format arm joint positions
                grip_str = f"{node.gripper_joint[0]}:{node.gripper_position[0]:.2f}" # Format gripper position
                print(f"\rArm: {arm_str} | Gripper: {grip_str}     ", end='')

            # Publish commands
            node.send_arm_command()
            node.send_gripper_command()
    except Exception as e:
        print(e)

    finally:
        # On exit, go back to initial positions
        node.arm_positions = [0]*5
        node.gripper_position = [0]
        node.send_arm_command()
        node.send_gripper_command()
        
        # Cleanup
        rclpy.shutdown()
        spinner.join()
        restoreTerminalSettings(settings)


if __name__ == '__main__':
    main()
