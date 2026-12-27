import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import TwistStamped


class VelocityMonitor(Node):
    def __init__(self):
        super().__init__('cmd_vel_monitor')
        self.sub = self.create_subscription(TwistStamped,'cmd_vel',self.cmd_callback,10)
        self.declare_parameter('max_speed',0.5)

    def cmd_callback(self,msg):
        lin_x = msg.twist.linear.x
        ang_z = msg.twist.angular.z
        max_speed = self.get_parameter('max_speed').get_parameter_value().double_value
        self.get_logger().info(f'Current max_speed limit: {max_speed:.2f} m/s')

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



