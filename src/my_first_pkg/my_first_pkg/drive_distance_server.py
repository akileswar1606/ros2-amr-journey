import rclpy
import time
from rclpy.node import Node
from rclpy.action import ActionServer,GoalResponse,CancelResponse
from example_interfaces.action import Fibonacci
from amr_interfaces.action import DriveDistance
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor

class DriveDistanceServer(Node):
    def __init__(self):
        super().__init__('drive_distance_server')
        self._cb_group = ReentrantCallbackGroup()
        self._action_server = ActionServer(self,DriveDistance,'drive_distance', execute_callback= self.execute_callback, goal_callback = self.goal_callback,
                                           cancel_callback=self.cancel_callback,callback_group = self._cb_group,)
        self.declare_parameter('max_distance',20.0)

    def cancel_callback(self,goal_handle):
        self.get_logger().info('Cancel requested! Stopping safely...')
        return CancelResponse.ACCEPT
    


    def execute_callback(self,goal_handle):
        target = goal_handle.request.target_distance
        self.get_logger().info(f'Driving {target} m...')

        feedback_msg = DriveDistance.Feedback()
        #feedback_msg.current_distance = []
        result = DriveDistance.Result()
        meter = 0.0

        while meter < target :
            if goal_handle.is_cancel_requested:
                goal_handle.canceled()
                self.get_logger().warning(f'STOPPED safely at {meter-1} m (CANCELED).')
                result.final_distance = feedback_msg.current_distance
                return result

            meter = meter + 1.0
            time.sleep(1.0)
            feedback_msg.current_distance = meter 
            goal_handle.publish_feedback(feedback_msg)
            self.get_logger().info(f'At {meter} m')


        goal_handle.succeed()
        result = DriveDistance.Result()
        result.success = True
        result.message  = "successfully Reached"
        result.final_distance = target
        self.get_logger().info(f'Result: {result}')
        return result

    def goal_callback(self,goal_request):
        max_distance = self.get_parameter('max_distance').value
        if  0>=  goal_request.target_distance>= max_distance:
            self.get_logger().info(f'REJECTED invalid distance: {goal_request.target_distance} m')
            return GoalResponse.REJECT

        self.get_logger().info(f'ACCEPTED distance: {goal_request.target_distance} m')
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
