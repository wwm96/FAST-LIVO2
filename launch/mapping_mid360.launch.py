#!/usr/bin/python3
# -*- coding: utf-8 -*-

import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from ament_index_python.packages import get_package_share_directory
from launch_ros.actions import Node

def generate_launch_description():
    
    config_file_dir = os.path.join(get_package_share_directory("fast_livo"), "config")
    rviz_config_file = os.path.join(get_package_share_directory("fast_livo"), "rviz_cfg", "fast_livo2.rviz")

    mid360_config_cmd = os.path.join(config_file_dir, "mid360_lio.yaml")

    use_rviz_arg = DeclareLaunchArgument(
        "use_rviz",
        default_value="True",
        description="Whether to launch Rviz2",
    )

    use_respawn_arg = DeclareLaunchArgument(
        'use_respawn', 
        default_value='False',
        description='Whether to respawn if a node crashes',
    )

    return LaunchDescription([
        use_rviz_arg,
        use_respawn_arg,

        ExecuteProcess(
            cmd=['bash', '-c', 
                 f'ros2 run fast_livo fastlivo_mapping --ros-args '
                 f'--params-file {mid360_config_cmd} '
                 f'-r __node:=laserMapping'],
            additional_env={'MALLOC_TRIM_THRESHOLD_': '1073741824', 'MALLOC_ARENA_MAX': '4'},
            output='screen',
            shell=False,
        ),

        Node(
            condition=IfCondition(LaunchConfiguration("use_rviz")),
            package="rviz2",
            executable="rviz2",
            name="rviz2",
            arguments=["-d", rviz_config_file],
            prefix='nice',
            output='screen'
        ),
    ])