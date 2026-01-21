from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='hello_world_cpp',
            executable='talker',
            name='talker',
            parameters=[{'freq': 2.0}]  
            output='screen'
        ),
        Node(
            package='hello_world_cpp',
            executable='listener',
            name='listener',
            output='screen'
        )
    ])  