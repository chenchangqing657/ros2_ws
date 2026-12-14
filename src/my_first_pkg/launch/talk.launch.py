from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='my_first_pkg',
            executable='talker',
            parameters=[{'rate':5.0}],
            output='screen',
        ),
        Node(
            package='my_first_pkg',
            executable='listener',
            output='screen',
        ),
    ])