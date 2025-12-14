# How does it works
Go inside `ros_ws/` and run `.././tools/<script_name>.sh` to setup, build or test workspace. 

Script `build_and_source.sh` is used to build the colcon workspace.

Both `build_and_source.sh` and `test_workspace.sh` launch a interactive shell with ROS Jazzy and `install/setup.bash` sourced, and set `$ROS_DOMAIN_ID` and `$TURTLEBOT3_MODEL`.

Although `setup_workspace.sh` create the colcon workspace, it doesn't create any ROS package. This can be achieved using `ros2 pkg create <package_name> --build-type ament_python --dependencies rclpy` in a sourced environment. Same goes for setting up conda, which can be done by running the `setup_conda.sh` script.

> [!WARNING]  
> Ensure to do 'conda deactivate' before running any of the 'tools/' directory script, as they might depend on python libraries installed by ROS2.

# User guide
## Test LeRobot SO-101 model
Display the robot configurations in RViz:
```
ros2 launch lerobot_description so101_display.launch.py
```
Simulate the robot in Gazebo:
```
ros2 launch lerobot_description so101_gazebo.launch.py
```

Launch controller:
```
ros2 launch lerobot_controller so101_controller.launch.py
```

Launch MoveIt to set configuration within RViz and send them to Gazebo:
```
ros2 launch lerobot_moveit so101_moveit.launch.py
``` 

## Try custom packages
Before using the below commands, please launch Gazebo simulation then the controller.

### Teleoperation
To teleoperate the SO-101, one must run the teleoperation node and then use its keyboard to control each joint independantly in the Gazebo simulation. The node code is based on the 'teleop_twist_keyboard' node from ROS2 tutorials, and publish commands to 'joint_trajectory/' topics.. 

It handle terminal UI and joint command publication in separate threads to avoid one process blocking the other.  

Run teleoperation node: 
```
ros2 run lerobot_teleop so101_teleop
```
### Recording
To record SO-101 movements, the recorder node must be running, and a record must be started. Commands can then be send to the SO-101, for example by using teleoperation. Once the record is finished, it can be stopped and saved in a '.csv' file in the 'trajectories/' directory. The node code uses the same principle for the terminal UI as the teleoperation node, and listen to the 'joint_state/' topic to record data.

It handle terminal UI and joint command publication in separate threads to avoid one process blocking the other.  

Run recorder node:
```
ros2 run lerobot_recorder so101_recorder
```
### Analyse records
The analyser node perform basic numpy and matplotlib operation to compute statistics and plot graphs of joints data of a record, using the '.csv' save files. It do so on all trajectories files of the 'trajectories/' directory. Results are saved in the 'analysis/' directory.

Run analyser node:
```
ros2 run lerobot_analyser so101_analyser
```
### Play records
To play recorded trajectories, the player node load the '.csv' file (filename is hard-coded), convert the data so it fits requirements, and publish it as 'JointTrajectory' messages to 'joint_trajectory/' topics.  

Run player node:
```
ros2 run lerobot_player so101_player
```

# License
This project is based on [RobotStudio SO-ARM100](https://github.com/TheRobotStudio/SO-ARM100) and adheres to their license.
