# Use the official ROS Jazzy desktop full image as a base image
FROM osrf/ros:jazzy-desktop-full

# CUSTOMIZE IMAGE BELOW THIS LINE -------------------------------------------
# N.B. : Current user is 'root' until any USER instruction

# Set bash as default shell for RUN commands
SHELL ["/bin/bash", "-c"]

RUN apt-get update && apt-get install -y \
    git \
    vim \
    nano \
    curl \
    wget \
    build-essential \
    python3-pip \
    python3-colcon-common-extensions \
    && rm -rf /var/lib/apt/lists/*

# Setup ROS Jazzy environment
RUN echo "source /opt/ros/jazzy/setup.bash" >> /etc/bash.bashrc

# Set default working directory to /workspace
WORKDIR /workspace




# Define running arguments
ARG USERNAME=devcontainer
ARG USER_ID=1001
ARG GROUPNAME=$USERNAME
ARG GROUP_ID=$USER_ID

# Create a non-root user, a hidden "config" directory, and configure its permission (because we're currently building as root)
RUN groupadd --gid $GROUP_ID $GROUPNAME \
    && useradd -s /bin/bash --uid $USER_ID --gid $GROUP_ID -m $USERNAME \
    && mkdir /home/$USERNAME/.config \
    && chown $USER_ID:$GROUP_ID /home/$USERNAME/.config

# Install necessary packages at build
RUN apt-get update \
    && apt-get install -y \
        git \
    && rm -rf /var/lib/apt/lists/*

# Change current user to $USERNAME
USER $USERNAME

# === CURRENT BUILDING USER IS NOW $USERNAME === #

# Change current working directory to workspace (creates it)
WORKDIR /workspace
