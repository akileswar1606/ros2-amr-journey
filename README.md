cat << 'END' > README.md
# ROS 2 AMR Journey (30-Day Build)
Environment: WSL2 (Ubuntu 26.04) | ROS 2 Lyrical Luth | Gazebo Jetty

## Projects / Packages
- `src/my_first_pkg`: TwistStamped `/cmd_vel` publisher & safety speed monitor (Day 1–2)

## Setup on Any Laptop
```bash
git clone [https://github.com/akileswar1606/ros2-amr-journey.git](https://github.com/akileswar1606/ros2-amr-journey.git) ~/ros2_ws
cd ~/ros2_ws
colcon build
source install/setup.bash