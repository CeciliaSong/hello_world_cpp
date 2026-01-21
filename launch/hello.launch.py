from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration   
from launch_ros.actions import Node

def generate_launch_description():
    declare_freq_arg = DeclareLaunchArgument(
        'freq',
        default_value='2.0',
        description='Publishing frequency for the talker node in Hz' \
    )
    freq = LaunchConfiguration('freq')

    return LaunchDescription([
        declare_freq_arg,
        Node(
            package='hello_world_cpp',
            executable='talker',
            name='talker',
            parameters=[{'freq': freq}],
            output='screen'
        ),
        Node(
            package='hello_world_cpp',
            executable='listener',
            name='listener',
            output='screen'
        )
    ])