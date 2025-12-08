#!/bin/bash
# Absolute path to this script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Exercise name = parent directory of the script's parent
EXERCISE="$(basename "$(dirname "$SCRIPT_DIR")")"

# Environment name
ENV_NAME="${EXERCISE}_env"

#  Check if conda environment exists
if ! conda env list | grep -qE "^\s*$ENV_NAME\s"; then
    echo "Error: Conda environment $ENV_NAME does not exist."
    echo "Please ensure you run setup_conda.sh before running this script."
    exit 1
fi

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
