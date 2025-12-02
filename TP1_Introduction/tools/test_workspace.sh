#!/bin/bash

# Open new bash with sourced environment
exec bash --rcfile <(echo "source /opt/ros/jazzy/setup.bash; source install/setup.bash; PS1='ROS2> '")
