import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
import csv
import time
import os
import numpy as np

TRAJ_DIR = "trajectories" 
JOINT_NAMES_ARM = ["1", "2", "3", "4", "5"]
JOINT_NAME_GRIPPER = ["6"]

class ReplayNode(Node):
    def __init__(self, traj_file):
        super().__init__('lerobot_player')

        # Create publishers for arm and gripper
        self.arm_pub = self.create_publisher(JointTrajectory, '/arm_controller/joint_trajectory', 10)
        self.gripper_pub = self.create_publisher(JointTrajectory, '/gripper_controller/joint_trajectory', 10)
        self.get_logger().info(f"Loading trajectory: {traj_file}")
        self.load_trajectory(traj_file)

    def load_trajectory(self, traj_file):
        path = os.path.join(TRAJ_DIR, traj_file)
        self.samples = []
        # Read CSV file
        with open(path, newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                stamp = float(row["timestamp"])
                arm_pos = [float(row[f"j{i}"]) for i in range(1,6)]
                grip_pos = [float(row["j6"])]
                self.samples.append((stamp, arm_pos, grip_pos))
        # Update timestamps to be relative to start
        t0 = self.samples[0][0]
        self.samples = [(s[0]-t0, s[1], s[2]) for s in self.samples]

    def replay(self):
        self.get_logger().info("Starting trajectory replay...")
        start_time = time.time()
        for i, (t, arm_pos, grip_pos) in enumerate(self.samples):
            now = time.time() - start_time
            sleep_time = t - now
            if sleep_time > 0:
                time.sleep(sleep_time)

            # Publish arm positions
            arm_msg = JointTrajectory()
            arm_msg.joint_names = JOINT_NAMES_ARM
            pt = JointTrajectoryPoint()
            pt.positions = arm_pos
            pt.time_from_start.sec = 0
            pt.time_from_start.nanosec = 100*1000000  # Each point takes 100ms
            arm_msg.points.append(pt)
            self.arm_pub.publish(arm_msg)

            # Publish gripper position
            grip_msg = JointTrajectory()
            grip_msg.joint_names = JOINT_NAME_GRIPPER
            pt_g = JointTrajectoryPoint()
            pt_g.positions = grip_pos
            pt_g.time_from_start.sec = 0
            pt_g.time_from_start.nanosec = 100*1000000
            grip_msg.points.append(pt_g)
            self.gripper_pub.publish(grip_msg)

        self.get_logger().info("Trajectory replay finished.")

def main(args=None):
    rclpy.init(args=args)
    # Replayed trajectory file
    traj_file = "trajectory_1.csv" # Replace with desired trajectory file

    node = ReplayNode(traj_file)
    node.replay()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
