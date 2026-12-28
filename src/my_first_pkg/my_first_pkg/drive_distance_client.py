import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from example_interfaces.action import Fibonacci

class DriveDistanceClient(Node):
    def __init__(self):
        super().__init__('drive_distance_client')
        self._action_client = ActionClient(self,Fibonacci,'drive_distance')

    def send_goal(self, meters):
        self._action_client.wait_for_server()
        goal = Fibonacci.Goal()
        goal.order = meters
        send_goal_future = self._action_client.send_goal_async(goal,feedback_callback = self.feedback_callback)
        send_goal_future.add_done_callback(self.goal_response_callback)
        self.get_logger().info(f'Sent goal: {meters} m')

    def feedback_callback(self,feedback_msg):
        progress = feedback_msg.feedback.sequence
        current_meter = progress[-1]
        self.get_logger().info(f'live feedback: AMR at {current_meter} m')

    def goal_response_callback(self,future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().warning('GOAL REJECTED!')
            rclpy.shutdown()
            return
        self.get_logger().info('Goal Accepted! waiting for result....')
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        result =future.result().result
        self.get_logger().info(f'Finished! Final Path: {result.sequence}')
        rclpy.shutdown()




def main(args=None):
    rclpy.init(args=args)
    node = DriveDistanceClient()
    node.send_goal(10)
    rclpy.spin(node)
    #rclpy.shutdown()


if __name__ == '__main__':
    main()