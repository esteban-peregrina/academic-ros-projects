## User guide
Display the robot configurations in RViz:
`ros2 launch lerobot_description so101_display.launch.py`
Simulate the robot in Gazebo:
`ros2 launch lerobot_description so101_gazebo.launch.py`

Launch controller:
`ros2 launch lerobot_controller so101_controller.launch.py`

Launch MoveIt to set configuration within RViz and send them to Gazebo:
`ros2 launch lerobot_moveit so101_moveit.launch.py` 

Run teleoperation node: 
`ros2 run lerobot_teleop so101_teleop`
---

## License

This project is based on [RobotStudio SO-ARM100](https://github.com/TheRobotStudio/SO-ARM100) and adheres to their license.
