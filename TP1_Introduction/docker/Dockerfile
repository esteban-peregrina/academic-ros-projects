# Héritage de l’image de base
FROM ros-lab-base:latest

SHELL ["/bin/bash", "-c"]

# Installer les dépendances du TP1
RUN apt-get update && apt-get install -y \
    ros-jazzy-turtlesim \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace
