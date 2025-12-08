import rclpy
from rclpy.node import Node
import sys, termios, tty
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint

# Lecture d'une seule touche
def get_key():
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        key = sys.stdin.read(1)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
    return key

class TeleopNode(Node):
    def __init__(self):
        super().__init__('teleop_lerobot')

        # Publisher pour le bras
        self.arm_pub = self.create_publisher(
            JointTrajectory,
            '/arm_controller/joint_trajectory',
            10
        )

        # Publisher pour la pince
        self.gripper_pub = self.create_publisher(
            JointTrajectory,
            '/gripper_controller/joint_trajectory',
            10
        )

        # Noms des joints
        self.arm_joints = ["1","2","3","4","5"]
        self.gripper_joint = ["6"]

        # Positions initiales
        self.arm_positions = [0.0]*5
        self.gripper_position = [0.0]

        # Pas de variation par touche
        self.step = 0.1
        self.gripper_step = 0.05

        self.get_logger().info("Téléopération active !")
        self.get_logger().info(
            "Bras : a/z/e/r/t: augmenter joint 1-5, q/s/d/f/g: diminuer joint 1-5\n"
            "Pince : o/p: ouvrir/fermer\nx: quitter"
        )

    # Publie la trajectoire complète du bras
    def send_arm_command(self):
        msg = JointTrajectory()
        msg.joint_names = self.arm_joints
        point = JointTrajectoryPoint()
        point.positions = self.arm_positions
        point.time_from_start.sec = 0
        point.time_from_start.nanosec = 200*1000000  # 200ms
        msg.points.append(point)
        self.arm_pub.publish(msg)

    # Publie la trajectoire de la pince
    def send_gripper_command(self):
        msg = JointTrajectory()
        msg.joint_names = self.gripper_joint
        point = JointTrajectoryPoint()
        point.positions = self.gripper_position
        point.time_from_start.sec = 0
        point.time_from_start.nanosec = 200*1000000
        msg.points.append(point)
        self.gripper_pub.publish(msg)

    # Affiche les positions
    def print_positions(self):
        arm_str = ' '.join([f"{j}:{p:.2f}" for j,p in zip(self.arm_joints,self.arm_positions)])
        grip_str = f"{self.gripper_joint[0]}:{self.gripper_position[0]:.2f}"
        self.get_logger().info(f"Arm: {arm_str} | Gripper: {grip_str}")

def main():
    rclpy.init()
    node = TeleopNode()

    try:
        while rclpy.ok():
            key = get_key()
            # Quitter
            if key == 'x':
                break

            # Bras ↑
            elif key == 'a':
                node.arm_positions[0] += node.step
            elif key == 'z':
                node.arm_positions[1] += node.step
            elif key == 'e':
                node.arm_positions[2] += node.step
            elif key == 'r':
                node.arm_positions[3] += node.step
            elif key == 't':
                node.arm_positions[4] += node.step

            # Bras ↓
            elif key == 'q':
                node.arm_positions[0] -= node.step
            elif key == 's':
                node.arm_positions[1] -= node.step
            elif key == 'd':
                node.arm_positions[2] -= node.step
            elif key == 'f':
                node.arm_positions[3] -= node.step
            elif key == 'g':
                node.arm_positions[4] -= node.step

            # Pince
            elif key == 'o':
                node.gripper_position[0] += node.gripper_step
            elif key == 'p':
                node.gripper_position[0] -= node.gripper_step

            # Publie les commandes
            node.send_arm_command()
            node.send_gripper_command()
            node.print_positions()

    except Exception as e:
        node.get_logger().error(str(e))

    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
