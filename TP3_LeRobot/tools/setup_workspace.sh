#!/bin/bash
set -e # stop on error

# Source ROS2 Jazzy
if [ -f /opt/ros/jazzy/setup.bash ]; then
source /opt/ros/jazzy/setup.bash
else
echo "ROS2 Jazzy not found in /opt/ros/jazzy!"
echo "Check installation or if inside the container."
exit 1
fi

# Setup variables
PARENT_DIR=$(realpath "$(dirname "$(dirname "$0")")")
WS_DIR="$PARENT_DIR/ros_ws"

echo "Workspace: $WS_DIR"

# Create workspace if it doesn't exist
if [ ! -d "$WS_DIR" ]; then
echo "Creating ROS2 workspace…"
mkdir -p "$WS_DIR/src"
else
# Ensure src directory exists
mkdir -p "$WS_DIR/src"
fi

# First build of the workspace
echo "Initial workspace build…"
cd "$WS_DIR"
colcon build --symlink-install

# Source the local workspace
echo "Sourcing local workspace…"
source install/setup.bash

# Final message
echo "Workspace successfully set up and sourced!"
echo "Packages can now be created in: $WS_DIR/src"
echo "Please ensure you run setup_conda.sh before running building or testing scripts."
