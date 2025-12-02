#!/bin/bash

# Build workspace
cd "$(dirname "$0")/../ros_ws"
colcon build --symlink-install

# Open new bash with sourced environment
exec bash --rcfile <(echo "source /opt/ros/jazzy/setup.bash; source install/setup.bash; PS1='ROS2> '")
