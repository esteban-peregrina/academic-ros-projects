# Use the official ROS Jazzy desktop full image as a base image
FROM osrf/ros:jazzy-desktop-full

# CUSTOMIZE IMAGE BELOW THIS LINE -------------------------------------------
# N.B. : Current user is 'root' until any USER instruction

# Set bash as default shell for RUN commands
SHELL ["/bin/bash", "-c"]

RUN apt-get update && apt-get install -y \
    build-essential \
    python3-colcon-common-extensions \
    git \
    curl \
    bash-completion \
    && rm -rf /var/lib/apt/lists/*

# Setup ROS Jazzy environment
RUN echo "source /opt/ros/jazzy/setup.bash" >> /etc/bash.bashrc

# Set default working directory to /root
WORKDIR /root

#Use "docker build -t ros-lab-base:latest ." in this folder to build this image for it to be used as a base image in other Dockerfiles
