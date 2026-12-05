# KKI 2026 – Robot Navigation Simulation

**ROS 2 Jazzy · Gazebo Harmonic · Python · OpenCV · RViz 2**

> Repository: `Project1-KKI-ASV-Robot-Simulation`

## Project Overview

This project contains a simulation workspace for a mobile robot navigation task. The environment is described in an SDF world and is configured from Python course data. A ROS 2 mission node follows a sequence of route segments, receives odometry and camera images, captures images at designated blue and green box locations, and publishes visualization data for RViz.

The route planner uses a **Catmull–Rom spline** to generate a smooth path and **Pure Pursuit** to calculate linear and angular velocity commands.

### Important scope clarification

Although the repository name contains **ASV**, the robot model currently stored in `kki_asv_world.sdf` is a **ground differential-drive robot** with two driven wheels, caster wheels, and a simulated camera. The current source files therefore document a ground-robot simulation, not a marine surface-vehicle model. Keep this description accurate in reports and presentations unless the project model is later changed to match an Autonomous Surface Vehicle (ASV) specification.

## Project Objectives

1. Build a configurable simulation environment in Gazebo Harmonic.
2. Define the field layout, markers, target boxes, start pose, and mission segments in Python.
3. Generate smooth navigation paths using Catmull–Rom spline interpolation.
4. Calculate robot velocity commands using the Pure Pursuit algorithm.
5. Exchange velocity, odometry, and camera data between ROS 2 and Gazebo through `ros_gz_bridge`.
6. Process camera images using OpenCV to inspect blue- and green-coloured box regions.
7. Visualize field markers, planned path, robot pose, trail, and image topics in RViz 2.
8. Run a standalone numerical test of the route-planning logic.

## System Architecture

```text
course.py ───────────────┐
                         ├──> generate_world.py ──> kki_asv_world.sdf ──> Gazebo Harmonic
                         │                                                   │
                         └──> mission.py <── planner.py                     │
                                  │                                         │
                                  ├── /cmd_vel ── ros_gz_bridge ─────────────┘
                                  ├── /ground_truth <── ros_gz_bridge <── Gazebo
                                  ├── /camera/image_raw <── ros_gz_bridge <── Gazebo
                                  ├── OpenCV image processing and photo capture
                                  └── RViz topics: /field_markers, /robot_markers,
                                      /plan, /trail, TF map → base_link
```

### Main workflow

1. `course.py` stores field coordinates and mission waypoints.
2. `generate_world.py` creates the Gazebo SDF world from the course configuration.
3. Gazebo runs the world and simulates the differential-drive robot, odometry, and camera.
4. `ros_gz_bridge` connects Gazebo Transport topics with ROS 2 topics.
5. `mission.py` reads odometry and camera images, calls the planner, publishes velocity commands, and performs photo actions at the two box locations.
6. RViz 2 displays the planned route, field markers, robot trail, and image topics.

## Repository Structure

```text
Project1-KKI-ASV-Robot-Simulation/
├── README.md
├── .gitignore
├── GITHUB_UPLOAD_GUIDE.md
├── package.xml
├── setup.py
├── setup.cfg
├── resource/
│   └── kki_asv_sim
├── launch/
│   └── kki_sim.launch.py
├── ROS2_PACKAGE_SETUP.md
├── course.py
├── planner.py
├── generate_world.py
├── mission.py
├── test_plan.py
├── kki_asv_world.sdf
├── kki.rviz
├── config/
│   └── ros_gz_bridge.yaml
└── docs/
    ├── PRAKTIKUM_NOTES.md
    └── screenshots/
        ├── 01_gazebo.png
        ├── 02_rviz.png
        ├── 03_blue_box_photo.png
        └── 04_green_box_photo.png
```

> The screenshot names above are the recommended names for the four evidence images you described. Rename your actual screenshots to these names, or update the Markdown image paths below to match their actual filenames.

## Source Code Description

| File | Responsibility |
|---|---|
| `course.py` | Defines the 30 m × 30 m field, red–green marker pairs, blue and green box positions, start pose, docking position, and mission segments. |
| `planner.py` | Implements Catmull–Rom path generation, Pure Pursuit control, angle normalization, and odometry pose conversion. |
| `generate_world.py` | Generates the Gazebo SDF world using the layout configured in `course.py`. |
| `kki_asv_world.sdf` | Contains the simulation world, field objects, differential-drive robot, camera sensor, drive plugin, and odometry publisher. |
| `mission.py` | Main ROS 2 node. Subscribes to odometry and camera topics, follows mission segments, publishes velocity commands, captures images, and publishes RViz visualization topics. |
| `test_plan.py` | Runs a standalone numerical test of the route planner and simplified robot motion model; it does not start ROS 2 or Gazebo. |
| `kki.rviz` | Provides the RViz 2 display configuration. |
| `config/ros_gz_bridge.yaml` | Defines the ROS 2 ↔ Gazebo bridge mappings for velocity, odometry, and camera topics. Verify the mappings on the target machine when running the integrated system. |
| `package.xml`, `setup.py`, `setup.cfg` | Define the `ament_python` package metadata, installed Python modules, runtime dependencies, and `kki_mission` command. |
| `launch/kki_sim.launch.py` | Starts Gazebo, the configured bridge, the mission node, and RViz 2 from one ROS 2 launch command. |
| `docs/PRAKTIKUM_NOTES.md` | Contains the practical-work background, objectives, method, program descriptions, test evidence, limitations, and conclusion. |

## Software Requirements

The project is prepared for the following environment:

- Ubuntu 24.04
- ROS 2 Jazzy
- Gazebo Harmonic
- Python 3
- NumPy
- OpenCV (`cv2`)
- `ros_gz_bridge`
- RViz 2

Install the main system packages:

```bash
sudo apt update
sudo apt install ros-jazzy-ros-gz python3-numpy python3-opencv
```

Source ROS 2 in every terminal used for ROS commands:

```bash
source /opt/ros/jazzy/setup.bash
```

Check the required tools:

```bash
ros2 --help
gz sim --help
ros2 pkg list | grep ros_gz
colcon --help
```

## Build as a ROS 2 Package

The repository root is configured as an `ament_python` package named `kki_asv_sim`. The existing `course.py`, `planner.py`, and `mission.py` files are installed as Python modules; they are not duplicated in a second source folder.

Place or clone the repository under a ROS 2 workspace `src/` directory. For a fresh workspace:

```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
git clone https://github.com/aisyalavisas-ux/Project1-KKI-ASV-Robot-Simulation.git kki_asv_sim
cd ~/ros2_ws
source /opt/ros/jazzy/setup.bash
sudo apt update
sudo apt install ros-jazzy-ros-gz python3-numpy python3-opencv
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install --packages-select kki_asv_sim
source install/setup.bash
```

For an existing local copy, place that repository directory under `~/ros2_ws/src/kki_asv_sim` before building.

## Launch the Complete Simulation

After the build succeeds and the workspace has been sourced, run:

```bash
ros2 launch kki_asv_sim kki_sim.launch.py
```

By default, the launch file starts Gazebo Harmonic, the ROS-Gazebo bridge, the `kki_mission` node, and RViz 2. Optional arguments are:

```bash
ros2 launch kki_asv_sim kki_sim.launch.py use_rviz:=false
ros2 launch kki_asv_sim kki_sim.launch.py start_gazebo:=false
ros2 launch kki_asv_sim kki_sim.launch.py start_bridge:=false
ros2 launch kki_asv_sim kki_sim.launch.py start_mission:=false
```

Use `start_gazebo:=false` only if the matching world is already running, and `start_bridge:=false` only if the configured ROS-Gazebo bridges are already active. See [`ROS2_PACKAGE_SETUP.md`](ROS2_PACKAGE_SETUP.md) for the complete package setup and verification steps.

## Manual Simulation Startup (Alternative)

The following separate-terminal method is retained for debugging and for users who prefer to start each component individually. Run the commands from the repository root.

### Terminal 1 – Gazebo world

```bash
cd ~/Downloads/KKI_ASV_Robot_Simulation
source /opt/ros/jazzy/setup.bash
gz sim -r kki_asv_world.sdf
```

### Terminal 2 – ROS 2 / Gazebo bridge

```bash
cd ~/Downloads/KKI_ASV_Robot_Simulation
source /opt/ros/jazzy/setup.bash
ros2 launch ros_gz_bridge ros_gz_bridge.launch.py \
  bridge_name:=kki_bridge \
  config_file:="$PWD/config/ros_gz_bridge.yaml"
```

The bridge configuration contains these mappings:

| ROS 2 topic | Direction | ROS 2 type | Gazebo type |
|---|---|---|---|
| `/cmd_vel` | ROS 2 → Gazebo | `geometry_msgs/msg/Twist` | `gz.msgs.Twist` |
| `/ground_truth` | Gazebo → ROS 2 | `nav_msgs/msg/Odometry` | `gz.msgs.Odometry` |
| `/camera/image_raw` | Gazebo → ROS 2 | `sensor_msgs/msg/Image` | `gz.msgs.Image` |

Check that the topics are available:

```bash
ros2 topic list | grep -E 'cmd_vel|ground_truth|camera/image_raw'
ros2 topic echo /ground_truth --once
```

### Terminal 3 – Mission controller

```bash
cd ~/Downloads/KKI_ASV_Robot_Simulation
source /opt/ros/jazzy/setup.bash
python3 mission.py
```

The mission node waits for odometry before starting navigation. Captured images are stored in `~/kki_photos` on the computer running the node.

### Terminal 4 – RViz 2

```bash
cd ~/Downloads/KKI_ASV_Robot_Simulation
source /opt/ros/jazzy/setup.bash
rviz2 -d kki.rviz
```

## Mission Sequence

The mission is configured as three segments in `course.py`:

1. **Blue box photo:** follow the route through the configured marker midpoints, reach the blue-box target, align the robot, and capture an image.
2. **Green box photo:** follow the next route segment, reach the green-box target, align the robot, and capture an image.
3. **Docking:** follow the final route segment to the configured docking pose.

The mission node uses the states `WAIT_ODOM`, `NAV`, `ALIGN`, `ACT`, and `DONE` to control the sequence.

## Simulation Evidence

The following figures document the Gazebo environment, RViz visualization, and the two captured box images. Replace the image filenames with the exact names stored in `docs/screenshots/` if they differ.

### Gazebo simulation

![Gazebo simulation](docs/screenshots/01_gazebo.png)

### RViz visualization

![RViz visualization](docs/screenshots/02_rviz.png)

### Blue box photo

![Blue box photo](docs/screenshots/03_blue_box_photo.png)

### Green box photo

![Green box photo](docs/screenshots/04_green_box_photo.png)

## Project Demonstration Video

## Project Demonstration Video

The demonstration video shows the robot simulation, autonomous navigation,
RViz visualization, and blue and green box image capture.

[▶ Watch Project Demonstration](https://drive.google.com/drive/folders/1jkNMkO_0L789tepR6YuTf7T6vdQblZ1S?usp=sharing)

## Testing and Results

The standalone command below tests the route-planning logic using a simplified numerical motion model:

```bash
python3 test_plan.py
```

Recorded output from the supplied project files:

```text
photo_blue ok [3.2, 6.29, -1.52]
photo_green ok [8.01, 4.8, 0.02]
dock ok [24.6, 2.41, -0.07]
total 130 s, jarak min ke marker/kotak 0.83 m
```

The three route segments reached the `ok` condition in this standalone numerical test. The estimated duration in that test was approximately 130 seconds, and the minimum distance reported against the configured markers/boxes was 0.83 m.

**Test scope:** this output is from `test_plan.py`. It verifies the planner under the simplified model used by that script. By itself, it does not prove that Gazebo, the ROS 2 bridge, camera processing, RViz, and the complete mission ran successfully together. Use the screenshots and demonstration video above as separate runtime evidence for the integrated simulation.

## Known Limitations

- The current SDF model is a ground differential-drive robot, not a marine ASV.
- The standalone planner test is not an integrated Gazebo/ROS 2 test.
- Camera colour inspection uses fixed HSV thresholds and may be affected by lighting and image conditions.
- The project currently runs `mission.py` directly as a Python script; it does not yet include a complete ROS 2 package setup (`package.xml`, `setup.py`, and a launch file).
- The bridge mappings should be verified against the installed Gazebo and ROS 2 versions on the target computer.
- The supplied repository does not include evidence of testing on a physical robot.

## Future Development

1. Confirm and align the robot model with the exact KKI task specification, particularly whether the required platform is a ground robot or an Autonomous Surface Vehicle.
2. Complete and document the `colcon build` and integrated launch verification on the target system.
3. Add repeatable integration tests for Gazebo, bridge topics, camera input, and mission-state transitions.
4. Record quantitative runtime metrics such as path-tracking error, mission duration, and photo-detection performance.
5. Document calibration procedures for HSV colour thresholds.

## Practical Work Documentation

For the practical-work report—including background, objectives, method, program descriptions, test results, limitations, and conclusion—see [`docs/PRAKTIKUM_NOTES.md`](docs/PRAKTIKUM_NOTES.md).

## Technical References

- [Gazebo Harmonic – ROS 2 integration](https://gazebosim.org/docs/harmonic/ros2_integration/)
- [Gazebo Harmonic – ROS installation](https://gazebosim.org/docs/harmonic/ros_installation/)
