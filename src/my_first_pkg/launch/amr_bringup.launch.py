import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    config = os.path.join(
        get_package_share_directory('my_first_pkg'),
        'config',
        'amr_params.yaml'
    )

    return LaunchDescription([
        Node(
            package='my_first_pkg',
            executable='drive_distance_server',
            name='My_AMR',
            output='screen',
            parameters=[config]
        ),
        Node(
            package='my_first_pkg',
            executable='drive_distance_client',
            name='My_controller',
            output='screen',
            parameters=[config],
        ),
    ])