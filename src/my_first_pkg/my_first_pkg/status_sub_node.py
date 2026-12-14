import rclpy
from rclpy.node import Node
from my_interfaces.msg import CarStatus

class StatusSub(Node):
    def __init__(self):
        super().__init__('status_sub')
        self.sub = self.create_subscription(CarStatus, 'car_status', self.on_msg, 10)
        
        
    def on_msg(self, msg):
        self.get_logger().info(
            f'收: x={msg.x:.2f} y={msg.y:.2f} yaw={msg.yaw:.2f} speed={msg.speed:.2f}')

def main():
    rclpy.init()
    node = StatusSub()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
        