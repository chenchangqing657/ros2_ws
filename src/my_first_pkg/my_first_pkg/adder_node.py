import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class Adder(Node):
    def __init__(self):
        super().__init__('adder')
        self.create_service(AddTwoInts,'add',self.handle_add)
        
    def handle_add(self, req, resp):
        self.get_logger().info(f'收到请求 a={req.a} b={req.b}')
        resp.sum = req.a + req.b
        return resp

def main():
    rclpy.init()
    node = Adder()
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