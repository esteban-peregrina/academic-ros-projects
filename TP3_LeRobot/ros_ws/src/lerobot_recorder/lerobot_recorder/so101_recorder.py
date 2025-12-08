import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
import csv
import sys
import termios
import tty
import os
import threading

msg = """
--- LeRobot SO-101 Joint Recorder ---
r : start recording
s : stop recording
v : save all trajectories
x : quit
------------------------------
"""

def saveTerminalSettings():
    if sys.platform == 'win32':
        return None
    return termios.tcgetattr(sys.stdin)

def restoreTerminalSettings(old_settings):
    if sys.platform == 'win32':
        return
    termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)

def getKey(settings):
    if sys.platform == 'win32':
        import msvcrt
        key = msvcrt.getwch()
    else:
        tty.setraw(sys.stdin.fileno())
        key = sys.stdin.read(1)
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)
    return key

def keyboard_thread(node, settings):
    while rclpy.ok():
        key = getKey(settings)
        if key == 'r':
            node.start_recording()
        elif key == 's':
            node.stop_recording()
        elif key == 'v':
            node.save_to_csv()
        elif key == 'x' or key == '\x03':
            node.get_logger().info("Shutting down.")
            break

class RecorderNode(Node):
    def __init__(self):
        super().__init__("lerobot_recorder")
        self.subscription = self.create_subscription(
            JointState,
            '/joint_states',
            self.joint_state_callback,
            10
        )
        self.recording = False
        self.current_traj = []
        self.trajectories = []
        self.last_msg = None
        self.get_logger().info("Recorder ready.")

    def joint_state_callback(self, msg):
        """ Save data only when recording """
        self.last_msg = msg
        if self.recording:
            self.current_traj.append({
                "stamp": msg.header.stamp.sec + msg.header.stamp.nanosec * 1e-9,
                "positions": list(msg.position)
            })

    def start_recording(self):
        self.current_traj = []
        self.recording = True
        self.get_logger().info(">> Recording started.")

    def stop_recording(self):
        if not self.recording:
            self.get_logger().warn("Not recording.")
            return
        self.recording = False
        self.trajectories.append(self.current_traj)
        self.get_logger().info(f">> Recording stopped. Length: {len(self.current_traj)} samples.")

    def save_to_csv(self):
        if len(self.trajectories) == 0:
            self.get_logger().warn("No trajectories to save.")
            return
        os.makedirs("trajectories", exist_ok=True)
        for i, traj in enumerate(self.trajectories):
            filename = f"trajectories/trajectory_{i+1}.csv"
            with open(filename, 'w', newline='') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow(["timestamp", "j1","j2","j3","j4","j5","j6"])
                for sample in traj:
                    writer.writerow([sample["stamp"]] + sample["positions"])
            self.get_logger().info(f">> Saved: {filename}")
        self.get_logger().info("All trajectories saved.")

def main(args=None):
    settings = saveTerminalSettings()
    
    # Initialize ROS 2
    rclpy.init(args=args)
    node = RecorderNode()
    
    # Start spinning in a separate thread
    spinner = threading.Thread(target=rclpy.spin, args=(node,))
    spinner.start()
    
    try:
        print(msg)
        keyboard_thread(node, settings)
    except Exception as e:
        print("Error:", e)
    finally:
        # Cleanup
        rclpy.shutdown()
        spinner.join()
        restoreTerminalSettings(settings)

if __name__ == '__main__':
    main()