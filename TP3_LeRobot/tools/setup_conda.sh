#!/bin/bash
# Absolute path to this script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Exercise name = parent directory of the script's parent
EXERCISE="$(basename "$(dirname "$SCRIPT_DIR")")"

# Environment name
ENV_NAME="${EXERCISE}_env"

echo "Configuring conda environment: $ENV_NAME"

# Check if conda is installed
if ! command -v conda &> /dev/null; then
    echo "Conda could not be found. Please install Anaconda or Miniconda."
    exit 1
fi

# Check if environment already exists
if conda env list | grep -q "$ENV_NAME"; then
    echo "$ENV_NAME environment already exists!"
else
    echo "Creating conda $ENV_NAME environment ..."
    # Activate the environment to install packages
    echo "Temporary activation of $ENV_NAME to install packages..."
    # shellcheck disable=SC1091
    source "$(conda info --base)/etc/profile.d/conda.sh"
    conda create -n "$ENV_NAME" python=3.12
    conda activate "$ENV_NAME"

    # List of packages to install
    PACKAGES=(
        numpy
        pandas
        matplotlib
        libstdcxx-ng
    )

    echo "Installing packages: ${PACKAGES[*]}"
    conda install -y -c conda-forge "${PACKAGES[@]}"
    conda deactivate
fi

echo "$ENV_NAME environment ready."
echo "Activate with: conda activate $ENV_NAME"
