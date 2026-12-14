import rclpy
from rclpy.node import Node
from my_interfaces.msg import CarStatus

class StatausPub(Node):
    def __init__(self):
        super().__init__('status_pub')
        self.pub = self.create_publisher(CarStatus, 'car_status', 10)
        self.i = 0.0
        self.timer = self.create_timer(0.5, self.tick)
        
    def tick(self):
        msg = CarStatus()
        msg.x = self.i
        msg.y = self.i * 2.0
        msg.yaw = 0.0
        msg.speed = 0.3
        self.pub.publish(msg)
        self.get_logger().info(f'发: x={msg.x} y= {msg.y}')
        self.i += 0.1
        
def main():
    rclpy.init()
    node = StatausPub()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
            
