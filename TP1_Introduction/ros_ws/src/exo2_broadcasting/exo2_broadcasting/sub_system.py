import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SubscriberNode(Node):
    def __init__(self, name):
        super().__init__(name)
        self.create_subscription(String, '/robot_status', self.callback, 10)

    def callback(self, msg):
        self.get_logger().info(f"{self.get_name()} received: {msg.data}")

def main(args=None):
    rclpy.init(args=args)
    node = SubscriberNode('sub_system')
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
