import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from example_interfaces.action import Fibonacci
from amr_interfaces.action import DriveDistance


class DriveDistanceClient(Node):
    def __init__(self):
        super().__init__('drive_distance_client')
        self._action_client = ActionClient(self, DriveDistance, 'drive_distance')
        self._goal_handle = None   # <-- ADD 1: store the active goal handle
        self.declare_parameter('distance',5.0)

    def send_goal(self, meters):
        self._action_client.wait_for_server()
        goal = DriveDistance.Goal()
        goal.target_distance = meters
        send_goal_future = self._action_client.send_goal_async(
            goal,
            feedback_callback=self.feedback_callback
        )
        send_goal_future.add_done_callback(self.goal_response_callback)
        self.get_logger().info(f'Sent goal: {meters} m')

    def feedback_callback(self, feedback_msg):
        progress = feedback_msg.feedback.current_distance
        current_meter = progress
        self.get_logger().info(f'live feedback: AMR at {current_meter} m')

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().warning('GOAL REJECTED!')
            rclpy.shutdown()
            return

        self._goal_handle = goal_handle   # <-- ADD 2: save it once accepted
        self.get_logger().info('Goal Accepted! waiting for result....')
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f'Finished! Final Path: {result.final_distance}')
        rclpy.shutdown()

    def cancel_goal(self):   # <-- ADD 3: send cancel request
        if self._goal_handle is not None:
            self.get_logger().warning('Sending CANCEL request...')
            future = self._goal_handle.cancel_goal_async()
            rclpy.spin_until_future_complete(self, future)
            self.get_logger().warning('Cancel request sent!')


def main(args=None):
    rclpy.init(args=args)
    node = DriveDistanceClient()
    distance = node.get_parameter('distance').value
    node.send_goal(distance)

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.cancel_goal()   # <-- ADD 4: trigger cancel on Ctrl+C
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()