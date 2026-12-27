from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(package='my_first_pkg',
             executable='talker',
             name='cmd_vel_publisher',
             output='screen',),

        Node(package='my_first_pkg',
             executable='listener',
             name='safety_monitor',
             output='screen',
             parameters=[{'max_speed': 0.5 }]),
             
    ])