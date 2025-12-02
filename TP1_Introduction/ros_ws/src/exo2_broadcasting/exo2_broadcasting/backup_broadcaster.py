import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from datetime import datetime, timedelta

class BackupBroadcaster(Node):
    def __init__(self):
        super().__init__('backup_broadcaster')
        self.status_pub = self.create_publisher(String, '/robot_status', 10)
        self.heartbeat_sub = self.create_subscription(String, '/robot_heartbeat', self.heartbeat_callback, 10)
        self.timer = self.create_timer(1.0, self.check_and_publish)
        self.last_heartbeat = datetime.min
        self.charge_level = 85
        self.position = (2, 3)
        self.failover_timeout = timedelta(seconds=3)  # délai avant que le backup prenne la main
        self.get_logger().info("BackupBroadcaster started")

    def heartbeat_callback(self, msg):
        self.last_heartbeat = datetime.now()
        self.get_logger().debug(f"Heartbeat received: {msg.data}")

    def check_and_publish(self):
        now = datetime.now()
        if now - self.last_heartbeat > self.failover_timeout:
            # Aucun heartbeat reçu récemment → prendre le relais
            msg = String()
            timestamp = now.strftime('%Y-%m-%d %H:%M:%S')
            msg.data = f"[FAILOVER] Robot OK, Battery: {self.charge_level}%, Position: {self.position}, Timestamp: {timestamp}"
            self.status_pub.publish(msg)
            self.get_logger().info(f"Failover active: broadcasting status: {msg.data}")
        else:
            self.get_logger().debug("Primary broadcaster active; backup waiting")

def main(args=None):
    rclpy.init(args=args)
    node = BackupBroadcaster()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
