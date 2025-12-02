import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from datetime import datetime

class RobotBroadcaster(Node):
    def __init__(self):
        super().__init__('robot_broadcaster')
        # Crée les publishers une seule fois ici
        self.status_pub = self.create_publisher(String, '/robot_status', 10)
        self.heartbeat_pub = self.create_publisher(String, '/robot_heartbeat', 10)
        self.timer = self.create_timer(1.0, self.publish_status)
        self.charge_level = 85
        self.position = (2, 3)

    def publish_status(self):
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        # Message status
        status_msg = String()
        status_msg.data = f"Robot OK, Battery: {self.charge_level}%, Position: {self.position}, Timestamp: {timestamp}"
        self.status_pub.publish(status_msg)
        self.get_logger().info(f"Broadcasting status: {status_msg.data}")

        # Message heartbeat
        heartbeat_msg = String()
        heartbeat_msg.data = f"Heartbeat at {timestamp}"
        self.heartbeat_pub.publish(heartbeat_msg)
        self.get_logger().info(f"Broadcasting heartbeat: {heartbeat_msg.data}")

def main(args=None):
    rclpy.init(args=args)
    node = RobotBroadcaster()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
