from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([

        # Camera node
        Node(
            package='camera_node',
            executable='camera',
            name='camera_node',
            output='screen'
        ),

        # Stairs detector node
        Node(
            package='stairs_detector',
            executable='stairs_detector',
            name='stairs_detector',
            output='screen'
        ),

        # Object detection node
        Node(
            package='object_detector',
            executable='object_detector',
            name='object_detector',
            output='screen'
        ),

        # Audio feedback node
        Node(
            package='audio_feedback',
            executable='audio',
            name='audio_feedback',
            output='screen'
        )
    ])
