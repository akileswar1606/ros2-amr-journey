import sys
import rclpy
from rclpy.node import Node
from std_srvs.srv import SetBool


class EStopClient(Node):
    def __init__(self):
        super().__init__('e_stop_client')
        self.client = self.create_client(SetBool, 'e_stop')

        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for /e_stop service....')


    def send_request(self,engage: bool):
        req = SetBool.Request()
        req.data = engage
        self.future = self.client.call_async(req)
        rclpy.spin_until_future_complete(self,self.future)
        return self.future.result()
    



def main(args=None):
    rclpy.init(args=args)

    if len(sys.argv) < 2:
        print('Usage: ros2 run my_first_pkg e_stop_client <true|false>')
        return

    engage = sys.argv[1].lower() == 'true'
    node = EStopClient()
    response = node.send_request(engage)

    node.get_logger().info(f'Result: success={response.success} | {response.message}')
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()


    