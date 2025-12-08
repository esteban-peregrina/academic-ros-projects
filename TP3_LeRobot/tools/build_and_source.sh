#!/bin/bash
# Absolute path to this script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Exercise name = parent directory of the script's parent
EXERCISE="$(basename "$(dirname "$SCRIPT_DIR")")"

# Environment name
ENV_NAME="${EXERCISE}_env"

# Save current conda state and deactivate temporarily
CONDA_WAS_ACTIVE=false
if [[ "$CONDA_DEFAULT_ENV" == "$ENV_NAME" ]]; then
    CONDA_WAS_ACTIVE=true
fi
conda deactivate 2>/dev/null || true

# Temporarily source ROS2 to build
source /opt/ros/jazzy/setup.bash

# Build workspace
cd "$(dirname "$0")/../ros_ws"
rm -rf build/ install/ log/
colcon build --symlink-install

# Open new bash with sourced environment
exec bash --rcfile <(cat <<EOF
# Custom promptss
PS1='ROS2> '

# Source ROS2
source /opt/ros/jazzy/setup.bash

# Source workspace
source install/setup.bash

# Source conda
source ~/miniconda3/etc/profile.d/conda.sh
conda activate $ENV_NAME

EOF
)
