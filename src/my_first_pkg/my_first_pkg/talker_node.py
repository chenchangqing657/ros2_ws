import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from rcl_interfaces.msg import SetParametersResult
from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy

class Talker(Node):
    def __init__(self):
        super().__init__('talker')
        self.declare_parameter('rate', 1.0)
        rate = self.get_parameter('rate').value
        qos = QoSProfile(
            reliability=ReliabilityPolicy.RELIABLE,
            depth=10,
        )
        self.pub = self.create_publisher(String, 'chatter', qos)
        self.n = 0
        self.timer = self.create_timer(1.0 / rate, self.tick)
        self.add_on_set_parameters_callback(self.on_param)

    def tick(self):
        self.n += 1
        self.pub.publish(String(data=f'msg {self.n}'))
        
    def on_param(self ,params):
        for p in params:
            if p.name == 'rate' and p.value > 0:
                self.destroy_timer(self.timer)
                self.timer = self.create_timer(1.0 / p.value, self.tick)
        return SetParametersResult(successful=True)


def main():
    rclpy.init()
    node = Talker()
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