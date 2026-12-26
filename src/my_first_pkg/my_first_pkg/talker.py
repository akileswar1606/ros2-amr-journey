import rclpy 
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import TwistStamped

class VelocityPublisher(Node):
    def __init__(self):
        super().__init__('cmd_vel_publisher')
        self.pub =self.create_publisher(TwistStamped,'cmd_vel',10)
        self.timer= self.create_timer(1.0,self.publish_cmd)
        self.count =0
        
    def publish_cmd(self):
        msg = TwistStamped()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id ='base_link'

        msg.twist.linear.x = 0.5
        msg.twist.angular.z= 0.2

        self.pub.publish(msg)
        self.get_logger().info(
            f'Publishing /cmd_vel -> linear.x: {msg.twist.linear.x:.2f},'
            f'angular.z:{msg.twist.angular.z:.2f}'
        )





def main(args=None):
    rclpy.init(args=args)
    node = VelocityPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
