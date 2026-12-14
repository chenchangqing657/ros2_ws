import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from rclpy.qos import QoSProfile, ReliabilityPolicy

class Listener(Node):
    def __init__(self):
        super().__init__('listener')
        qos = QoSProfile(
                    reliability=ReliabilityPolicy.BEST_EFFORT,
                    depth=10,
                )
        self.create_subscription(String, 'chatter', self.cb, qos)

    def cb(self, msg):
        self.get_logger().info(f'收到: {msg.data}')


def main():
    rclpy.init()
    node = Listener()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        try:
            rclpy.shutdown()   
        except Exception:
            pass 