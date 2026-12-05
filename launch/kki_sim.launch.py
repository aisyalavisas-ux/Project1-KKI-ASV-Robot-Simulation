"""Bring up the KKI Gazebo world, ROS-Gazebo bridge, mission node and RViz."""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    package_share = get_package_share_directory('kki_asv_sim')
    bridge_share = get_package_share_directory('ros_gz_bridge')

    world_file = os.path.join(package_share, 'worlds', 'kki_asv_world.sdf')
    bridge_config = os.path.join(package_share, 'config', 'ros_gz_bridge.yaml')
    rviz_config = os.path.join(package_share, 'rviz', 'kki.rviz')
    bridge_launch = os.path.join(bridge_share, 'launch', 'ros_gz_bridge.launch.py')

    start_gazebo = LaunchConfiguration('start_gazebo')
    start_bridge = LaunchConfiguration('start_bridge')
    start_mission = LaunchConfiguration('start_mission')
    use_rviz = LaunchConfiguration('use_rviz')

    return LaunchDescription([
        DeclareLaunchArgument(
            'start_gazebo', default_value='true',
            description='Start Gazebo Harmonic with the project world.',
        ),
        DeclareLaunchArgument(
            'start_bridge', default_value='true',
            description='Start the ROS 2 <-> Gazebo topic bridge.',
        ),
        DeclareLaunchArgument(
            'start_mission', default_value='true',
            description='Start the KKI mission controller node.',
        ),
        DeclareLaunchArgument(
            'use_rviz', default_value='true',
            description='Start RViz 2 with the project display configuration.',
        ),
        ExecuteProcess(
            cmd=['gz', 'sim', '-r', world_file],
            output='screen',
            condition=IfCondition(start_gazebo),
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(bridge_launch),
            launch_arguments={
                'bridge_name': 'kki_bridge',
                'config_file': bridge_config,
            }.items(),
            condition=IfCondition(start_bridge),
        ),
        Node(
            package='kki_asv_sim',
            executable='kki_mission',
            name='kki_mission',
            output='screen',
            condition=IfCondition(start_mission),
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            arguments=['-d', rviz_config],
            output='screen',
            condition=IfCondition(use_rviz),
        ),
    ])
