# ROS 2 Sensor Guard

## Overview

`ros2_sensor_guard` is a ROS 2 Python package that monitors sensor values and classifies them into four statuses: `NORMAL`, `WARNING`, `ERROR`, and `INVALID`.

It receives sensor values through a ROS 2 topic and publishes the classification result through another topic.

This package can be used for basic sensor monitoring in mobile robots and other robotics applications.

## Features

- Receives sensor values using ROS 2 topics.
- Classifies sensor values into four statuses.
- Supports configurable warning and error thresholds.
- Detects invalid values such as NaN and infinity.
- Includes automated tests using pytest.

## Requirements

- Ubuntu 24.04
- ROS 2 Jazzy
- Python 3.12
- `rclpy`
- `std_msgs`

## Installation

Create a ROS 2 workspace:

```bash
mkdir -p ~/ros2_sensor_guard_ws/src
cd ~/ros2_sensor_guard_ws/src
```

Clone this repository:

```bash
git clone https://github.com/YOUR_GITHUB_ID/ros2_sensor_guard.git
```

Build the package:

```bash
cd ~/ros2_sensor_guard_ws
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
source install/setup.bash
```

Replace `YOUR_GITHUB_ID` with your GitHub username.

## Usage

### 1. Start the monitoring node

```bash
ros2 run ros2_sensor_guard sensor_guard
```

### 2. Publish a sensor value

Open another terminal and source the ROS 2 environment:

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_sensor_guard_ws/install/setup.bash
```

Publish a sensor value:

```bash
ros2 topic pub --once /sensor_value std_msgs/msg/Float32 "{data: 25.0}"
```

### 3. Check the monitoring result

```bash
ros2 topic echo /sensor_status
```

The output will be:

```text
data: NORMAL
```

## Classification Rules

The default thresholds are:

| Sensor value | Status |
|---|---|
| Less than 50 | NORMAL |
| 50 or more and less than 80 | WARNING |
| 80 or more | ERROR |
| NaN or infinity | INVALID |

### Change thresholds

The thresholds can be changed using ROS 2 parameters:

```bash
ros2 run ros2_sensor_guard sensor_guard --ros-args -p warning_threshold:=30.0 -p error_threshold:=60.0
```

The warning threshold must be lower than the error threshold.

## Topics

| Topic | Message type | Direction |
|---|---|---|
| `/sensor_value` | `std_msgs/msg/Float32` | Subscribe |
| `/sensor_status` | `std_msgs/msg/String` | Publish |

## Running Tests

Run the package tests:

```bash
colcon test --packages-select ros2_sensor_guard
```

Display the test results:

```bash
colcon test-result --verbose
```

## License

This project is licensed under the Apache License 2.0.
See the `LICENSE` file for details.

## Author

Copyright (c) 2026 Gripen-628
