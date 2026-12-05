# ROS 2 Package Setup – KKI ASV Simulation

The repository root is packaged as an `ament_python` package named `kki_asv_sim`. The existing top-level Python files remain the single source of truth; the setup installs `course.py`, `planner.py`, and `mission.py` as Python modules. No duplicate source-code folder is introduced.

## Package files

- `package.xml` – package metadata and runtime dependencies.
- `setup.py` and `setup.cfg` – install the Python modules and expose the `kki_mission` executable.
- `resource/kki_asv_sim` – ament resource-index marker.
- `launch/kki_sim.launch.py` – launches Gazebo, the ROS-Gazebo bridge, the mission node, and RViz 2.

## Apply the package files

Extract the package-upgrade ZIP into the root of the existing repository. Merge the `resource/` and `launch/` folders with the existing project. Do not replace `course.py`, `planner.py`, `mission.py`, `generate_world.py`, the SDF world, or the existing bridge/RViz configuration.

## Build in a ROS 2 workspace

A ROS 2 package must be located under a workspace `src/` directory. The simplest reproducible setup is to clone the repository directly into that location:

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

If building from the existing local repository instead of cloning a second copy, place that repository directory under `~/ros2_ws/src/kki_asv_sim` first, then run the build commands from `~/ros2_ws`.

## Launch the simulation

```bash
ros2 launch kki_asv_sim kki_sim.launch.py
```

The launch file starts these components by default:

1. Gazebo Harmonic with `kki_asv_world.sdf`.
2. `ros_gz_bridge` using `config/ros_gz_bridge.yaml`.
3. The `kki_mission` node installed from `mission.py`.
4. RViz 2 using `kki.rviz`.

Optional launch arguments:

```bash
ros2 launch kki_asv_sim kki_sim.launch.py use_rviz:=false
ros2 launch kki_asv_sim kki_sim.launch.py start_gazebo:=false
ros2 launch kki_asv_sim kki_sim.launch.py start_bridge:=false
ros2 launch kki_asv_sim kki_sim.launch.py start_mission:=false
```

Use `start_gazebo:=false` only if the matching Gazebo world is already running. Use `start_bridge:=false` only if the required ROS-Gazebo bridges are already active.

## Verify ROS topics

Open another terminal and source the workspace:

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 topic list | grep -E 'cmd_vel|ground_truth|camera/image_raw|field_markers|robot_markers|plan|trail'
ros2 topic echo /ground_truth --once
```

## Run the standalone planner test

From the repository source directory:

```bash
python3 test_plan.py
```

This is a numerical planner test only. It does not launch Gazebo or ROS 2.

## Validation status and limitations

- The added Python files and launch file are syntax-checked, and the package XML is parsed for well-formedness.
- A full `colcon build` and integrated launch must still be run on the target Ubuntu 24.04 / ROS 2 Jazzy / Gazebo Harmonic machine. This execution environment does not contain that ROS installation.
- Confirm that the installed Jazzy `ros_gz_bridge` package contains `launch/ros_gz_bridge.launch.py` and that all three configured bridge topics are present at runtime.
- The current SDF describes a ground differential-drive robot. Confirm that this matches the assignment specification before describing the system as an Autonomous Surface Vehicle.
- The repository does not yet declare an open-source distribution license. `UNLICENSED` is used in the package metadata; do not assume the source may be redistributed without permission.
