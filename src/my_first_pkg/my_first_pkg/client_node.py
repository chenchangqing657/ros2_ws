import sys
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

def main():
    rclpy.init()
    node = Node('client')
    cli = node.create_client(AddTwoInts,'add')
    
    while not cli.wait_for_service(timeout_sec=1.0):
        node.get_logger().info('等待服务 add 上线...')
        
    req = AddTwoInts.Request()
    req.a = 2
    req.b = 3
    
    future = cli.call_async(req)
    rclpy.spin_until_future_complete(node, future)
    
    if future.result() is not None:
        node.get_logger().info(f'结果: {future.result().sum}')
    else:
        node.get_logger().error('调用失败')
        
    node.destroy_node()
    try:
        rclpy.shutdown()
    except Exception:
        pass
    
if __name__ == '__main__':
    sys.exit(main())
    