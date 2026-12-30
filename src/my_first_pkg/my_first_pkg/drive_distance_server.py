import rclpy
import time
from rclpy.node import Node
from rclpy.action import ActionServer,GoalResponse,CancelResponse
from example_interfaces.action import Fibonacci
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor

class DriveDistanceServer(Node):
    def __init__(self):
        super().__init__('drive_distance_server')
        self._cb_group = ReentrantCallbackGroup()
        self._action_server = ActionServer(self,Fibonacci,'drive_distance', execute_callback= self.execute_callback, goal_callback = self.goal_callback,
                                           cancel_callback=self.cancel_callback,callback_group = self._cb_group,)

    def cancel_callback(self,goal_handle):
        self.get_logger().info('Cancel requested! Stopping safely...')
        return CancelResponse.ACCEPT
    


    def execute_callback(self,goal_handle):
        target = goal_handle.request.order
        self.get_logger().info(f'Driving {target} m...')

        feedback_msg = Fibonacci.Feedback()
        feedback_msg.sequence =[]
        result = Fibonacci.Result()



        for meter in range(1,target+1):
            if goal_handle.is_cancel_requested:
                goal_handle.canceled()
                self.get_logger().warning(f'STOPPED safely at {meter-1} m (CANCELED).')
                result.sequence = feedback_msg.sequence
                return result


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

    executor = MultiThreadedExecutor()
    executor.add_node(node)

    try:
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()

if __name__ == '__main__':
    main()
