import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import TwistStamped
from rcl_interfaces.msg import SetParametersResult
from std_srvs.srv import SetBool


class VelocityMonitor(Node):
    def __init__(self):
        super().__init__('cmd_vel_monitor')
        self.sub = self.create_subscription(TwistStamped,'cmd_vel',self.cmd_callback,10)
        self.declare_parameter('max_speed',0.5)
        self.add_on_set_parameters_callback(self._on_set_parameter_change)
        self.e_stop_active = False
        self.srv = self.create_service(SetBool,'e_stop',self.handle_e_stop)

    def handle_e_stop(self,request,response):
        self.e_stop_active = request.data
        state = 'ENGAGED' if self.e_stop_active else 'RELEASED'
        response.success = True
        response.message = f'Emergency stop {state}'
        self.get_logger().warning(response.message)
        return response


    def _on_set_parameter_change(self,params):
        for param in params:
            if params.name == 'max_speed':
                if not (0.0 <= param.value  <= 6.0):
                    self.get_logger().warning(f'Rejected unsafe max_speed: {param.value}')
                    return SetParametersResult(successful=False, reason='Must be between 0.0 and 6.0')
            return SetParametersResult(successful=True)
        

    def cmd_callback(self,msg):
        lin_x = msg.twist.linear.x
        ang_z = msg.twist.angular.z
        max_speed = self.get_parameter('max_speed').get_parameter_value().double_value
        self.get_logger().info(f'Current max_speed limit: {max_speed:.2f} m/s')

        if self.e_stop_active:
            self.get_logger().warning('E-STOP ACTIVE - blocking veleocity commands!')
            return

        if abs(lin_x) > max_speed:
            self.get_logger().warning(
                f'SAFETY LIMIT! linear.x={lin_x:.2f} m/s exceeds {max_speed:.2f} m/s'
            )
        else:
            self.get_logger().info(
                f'OK -> linear.x= {lin_x:.2f} , angular.z= {ang_z:.2f}'
            )
            


def main(args=None):
    rclpy.init(args=args)
    node = VelocityMonitor()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__=="__main__":
    main()



