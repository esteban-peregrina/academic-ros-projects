from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(package='exo2_broadcasting', executable='robot_broadcaster', name='robot_broadcaster'),
        Node(package='exo2_broadcasting', executable='sub_system', name='sub_system1'),
        Node(package='exo2_broadcasting', executable='sub_system', name='sub_system2'),
        Node(package='exo2_broadcasting', executable='sub_system', name='sub_system3'),
        Node(package='exo2_broadcasting', executable='backup_broadcaster', name='backup_broadcaster'),
    ])
