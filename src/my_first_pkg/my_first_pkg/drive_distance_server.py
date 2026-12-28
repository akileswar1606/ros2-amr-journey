import rclpy
import time
from rclpy.node import Node
from rclpy.action import ActionServer,GoalResponse
from example_interfaces.action import Fibonacci

class DriveDistanceServer(Node):
    def __init__(self):
        super().__init__('drive_distance_server')
        self._action_server = ActionServer(self,Fibonacci,'drive_distance',execute_callback= self.execute_callback, goal_callback = self.goal_callback)

    def execute_callback(self,goal_handle):
        target = goal_handle.request.order
        self.get_logger().info(f'Driving {target} m...')

        feedback_msg = Fibonacci.Feedback()
        feedback_msg.sequence =[]


        for meter in range(1,target+1):
            time.sleep(1.0)
            feedback_msg.sequence.append(meter)
            goal_handle.publish_feedback(feedback_msg)
            self.get_logger().info(f'At {meter} m')

        goal_handle.succeed()
        result = Fibonacci.Result()
        result.sequence = [target]
        self.get_logger().info(f'Result: {result}')
        return result

    def goal_callback(self,goal_request):
        if goal_request.order <= 0:
            self.get_logger().info(f'REJECTED invalid distance: {goal_request.order} m')
            return GoalResponse.REJECT

        self.get_logger().info(f'ACCEPTED distance: {goal_request.order} m')
        return GoalResponse.ACCEPT



def main(args=None):
    rclpy.init(args=args)
    node = DriveDistanceServer()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()
