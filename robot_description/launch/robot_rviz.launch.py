from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution, Command
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch_ros.parameter_descriptions import ParameterValue

def generate_launch_description():

    pkg_share = FindPackageShare("robot_description")

    xacro_file = PathJoinSubstitution([
        pkg_share,
        "urdf",
        "robot.urdf.xacro"
    ])

    rviz_config = PathJoinSubstitution([
        pkg_share,
        "rviz",
        "simple_arm.rviz"
    ])

    use_sim_time = LaunchConfiguration("use_sim_time")

    # Robot State Publisher node with ParameterValue wrapping Command
    robot_state_publisher = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        output="screen",
        parameters=[{
            "use_sim_time": use_sim_time,
            "robot_description": ParameterValue(Command(["xacro ", xacro_file]), value_type=str)
        }],
    )

    # Joint State Publisher GUI node
    joint_state_publisher_gui = Node(
        package="joint_state_publisher_gui",
        executable="joint_state_publisher_gui",
        name="joint_state_publisher_gui",
        output="screen",
        parameters=[{"use_sim_time": use_sim_time}],
    )

    # RViz node
    rviz_node = Node(
        package="rviz2",
        executable="rviz2",
        output="screen",
        arguments=["-d", rviz_config],
        parameters=[{"use_sim_time": use_sim_time}],
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            "use_sim_time",
            default_value="false",
            description="Use simulation time"),
        robot_state_publisher,
        joint_state_publisher_gui,
        rviz_node,
    ])

