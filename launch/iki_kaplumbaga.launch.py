from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    hiz1_arg = DeclareLaunchArgument(
        'hiz1',
        default_value='1.0',
        description='Birinci kaplumbaganin hizi',
    )
    hiz2_arg = DeclareLaunchArgument(
        'hiz2',
        default_value='2.5',
        description='Ikinci kaplumbaganin hizi',
    )

    hiz1 = LaunchConfiguration('hiz1')
    hiz2 = LaunchConfiguration('hiz2')

    sim1 = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt1',
        name='sim',
    )

    sim2 = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt2',
        name='sim',
    )

    hareket1 = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt1',
        name='daire_kontrol',
        parameters=[{'linear_x': hiz1, 'angular_z': 1.0}],
    )

    hareket2 = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt2',
        name='daire_kontrol',
        parameters=[{'linear_x': hiz2, 'angular_z': 1.5}],
    )

    return LaunchDescription(
        [hiz1_arg, hiz2_arg, sim1, sim2, hareket1, hareket2]
    )

