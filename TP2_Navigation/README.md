# How does it works
Go inside `ros_ws/` and run `.././tools/<script_name>.sh` to setup, build or test workspace. 

Script `build_and_source.sh` is used to build the colcon workspace.

Both `build_and_source.sh` and `test_workspace.sh` launch a interactive shell with ROS Jazzy and `install/setup.bash` sourced, and set `$ROS_DOMAIN_ID` and `$TURTLEBOT3_MODEL`.

Although `setup_workspace.sh` create the colcon workspace, it doesn't setup the ROS package. Which can be done using `ros2 pkg create <package_name> --build-type ament_python --dependencies rclpy` in a sourced environment.

# Reminders
Please keep `setup.cfg` and the entrypoint field in `setup.py` updated for the executable files to be detected.
