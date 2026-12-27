

# DeepHand — An Open-Source Tactile Dexterous Hand for the Robot Learning Era

Robot Hand feels world
# what DeepOpen add to 

## sensors
now integrates pressure, tactile, infrared and hyperspectral sensors, which greatly enhance environmental perception and object recognition accuracy, and can capture subtle physical and spectral features that traditional sensors cannot easily detect.

## BCI

Meanwhile, we are developing brain-controlled dexterous hands. This technology is designed to achieve more natural and precise human-machine interaction, laying a solid technical foundation for the arrival of the full robot era.


中文  [中文](https://github.com/open-embodied/deephand/blob/main/README-cn.md)

How to build your own dexterous hand from scratch: [Build Your Own Dexterous Hand from Zero](https://aie.gitcc.com/embodied/deephand.html)

<div align="center">

Type 1:

**16 total DoF · 13 active DoF · 283 tri-axial tactile units · ≈ 700 g · BOM ≈ $3,000 · Assembly < 3 hours**

Video: https://youtu.be/iURae_rHcwY

*An open-source tactile dexterous hand platform — direct-drive low impedance · native tactile integration · full-stack open software*

Type 2: The image above corresponds to Type 2, at a cost of 5,000 RMB.

Photo ![](https://github.com/open-embodied/deephand/blob/main/images/deephand123.jpg)

This project is a one-to-one replica and Chinese community edition of the **MIDAS Hand** from the UCLA RoMeLa lab, renamed **DeepHand**.


want buy this hand??   yuanzhongqiao@deepopen.com
wechat  gitpp88
</div>

---

## Table of Contents

- [Project Introduction](#project-introduction)
- [Project Background and Development Process](#project-background-and-development-process)
- [Core Specifications](#core-specifications)
- [Comparison with Similar Dexterous Hands](#comparison-with-similar-dexterous-hands)
- [Repository Structure](#repository-structure)
- [Reproduction Guide: Building a DeepHand from Scratch](#reproduction-guide-building-a-deephand-from-scratch)
  - [Step 1: Material Procurement](#step-1-material-procurement)
  - [Step 2: 3D Printing Structural Parts](#step-2-3d-printing-structural-parts)
  - [Step 3: Mechanical Assembly](#step-3-mechanical-assembly)
  - [Step 4: Control API Installation and Debugging](#step-4-control-api-installation-and-debugging)
  - [Step 5: First Homing Calibration](#step-5-first-homing-calibration)
  - [Step 6: Tactile Sensor Integration](#step-6-tactile-sensor-integration)
  - [Step 7: MuJoCo Simulation](#step-7-mujoco-simulation)
  - [Step 8: Camera Teleoperation](#step-8-camera-teleoperation)
- [Troubleshooting](#troubleshooting)
- [Research Outlook](#research-outlook)
- [Acknowledgments and License](#acknowledgments-and-license)

---

## Project Introduction

**DeepHand** is a fully open-source anthropomorphic tactile dexterous hand platform, replicated one-to-one from the **MIDAS Hand** (*Modular low-Impedance Directly-driven Anthropomorphic Sensing Hand*, arXiv:2607.14487) released in 2026 by the Robotics and Mechanisms Laboratory (RoMeLa, Prof. Dennis Hong's team) at the University of California, Los Angeles (UCLA).

Its design goal is to satisfy, on a **single platform**, all the core requirements that robot learning research places on an end effector:

1. **Human scale**: The complete unit measures 205 × 120 × 55 mm and weighs about 700 g, close to an adult human hand. It can be mounted on the end of common 6/7-DoF robotic arms without occupying forearm space (only a printed adapter is needed).
2. **Native tactile sensing**: The fingertips of four fingers integrate PaXini GEN3 tri-axial tactile sensors, totaling **283 tactile units (taxels)**, capable of simultaneously sensing normal pressure, lateral shear force, and slip signals at up to 83.3 Hz.
3. **Direct-drive low impedance**: 13 identical ROBOTIS Dynamixel XM335-T323-T servo motors **directly drive** rigid linkages with no cable transmission, supporting backdrivability (fingers can be moved directly by hand), reducing the tensioning, calibration, and maintenance burden of tendon-driven designs.
4. **Modular and low cost**: The index/middle/ring fingers are completely identical detachable modules, with finger replacement in **< 15 minutes**; BOM cost is about **$3,000**; full assembly takes **< 3 hours** once proficient.
5. **Full-stack openness**: CAD (Onshape/STEP), BOM, assembly documentation, PCB engineering, Python control API, MuJoCo simulation model, human hand retargeting, and camera teleoperation toolchain are all open source.

The project has passed **10,000+ finger open-close** durability tests and includes hardware consistency repeatability test data.

### What Can It Do?

- **Dexterous in-hand manipulation**: Continuously open and close scissors while holding them, and adjust object pose using finger coordination without putting the tool down
- **Tactile force-control closed loop**: Real-time feedback of force changes at the moment of contact, supporting slip detection and compliant grasping
- **Visual teleoperation**: A single camera recognizes MediaPipe human hand keypoints → retargeting → real robot/simulation
- **Imitation learning data collection**: Synchronized joint + tactile data streams, directly interfacing with robot learning training pipelines
- **Sim2Real**: MuJoCo full-hand model (including PIP–DIP closed-loop linkage constraints) synchronized with the real robot

---

## Project Background and Development Process

### Why Do We Need a "Reachable" Tactile Dexterous Hand?

Dexterous manipulation algorithms are data-hungry, but existing hardware has long compromised across four dimensions:

- **Commercial dexterous hands** (Allegro, Sharpa, Wuji, etc.): Strong performance but expensive and closed, difficult to modify;
- **Open-source dexterous hands** (LEAP Hand, RUKA, ORCA, CRAFT, etc.): Most lack tactile sensing, or use tendon-driven structures, where cable wear and repeated calibration make long-term experimental maintenance costly.

The answer of the MIDAS Hand (the prototype of this repository, DeepHand) is a combination of **direct drive + native tactile sensing + 3D-printed modularity + full-stack software**:

| Design Decision | Problem Solved |
|---|---|
| Direct-drive low impedance (no tendon drive) | Eliminates cable tensioning/wear/calibration maintenance; backdrivability lets fingers be moved directly by external hand force, making human-robot interaction safe and compliant |
| DIP passive cross four-bar linkage coupling | The DIP joints of non-thumb fingers are underactuated-coupled to the PIP via a four-bar linkage, achieving 16 joint DoF with 13 active DoF, approaching the enveloping grasp morphology of a human hand |
| Fingertip tri-axial tactile array | Lets the robot know not only "where the finger is" but also "whether contact has occurred and in which direction the force is changing" — the hardware prerequisite for slip detection and force-control closed loops |
| All motors built into the palm | All 13 motors and electronics are integrated within the hand space, requiring no forearm space; changing robotic arms only needs a 3D-printed adapter |
| Same motor × same finger module | Single motor model (XM335-T323-T) ×13; index/middle/ring fingers are the same module, making spare parts, repair, and replacement extremely low-cost |

### Development and Open-Source Process (Timeline)

1. **Concept and mechanism design**: Determined the direct-drive + passive coupled linkage scheme, completed Onshape parametric CAD design;
2. **Electronics integration**: Designed the palm TTL power/communication board PCB (see `communication_board/`), 13 Dynamixel daisy chain + PaXini GEN3 high-speed tactile board;
3. **Software stack development**: `deephand_api` (motor/tactile drivers and calibration) → `deephand_mujoco` (full-hand MJCF/URDF simulation) → `deephand_retargeter` (dex-retargeting wrapper) → `deephand_teleop` (MediaPipe camera teleoperation);
4. **Durability and consistency testing**: 10,000+ open-close cycles, repeatability calibration tests;
5. **Full-stack open-source release**: CAD/BOM/assembly guide/PCB/four software repositories all made public, with official procurement bundles launched in collaboration with ROBOTIS and PaXini (Dynamixel Bundle ≈ $2,557 + tactile development kit), paper submitted to ICRA;
6. **Community replication**: This project (DeepHand) is a one-to-one replica Chinese community edition based on the official open-source files, with code logic and hardware design fully consistent, only renaming the project and completing Chinese documentation.

---

## Core Specifications

| Parameter | Value |
|---|---|
| Total DoF | 16 DoF (13 active + 3 passive) |
| Actuation | 13 × Dynamixel XM335-T323-T (direct drive) |
| Tactile | 283 tri-axial taxels (thumb 127 + index/middle/ring 52 each), up to 83.3 Hz |
| Dimensions | 205 × 120 × 55 mm |
| Weight | ≈ 700 g |
| BOM | ≈ $3,000 |
| Assembly time | < 3 hours (proficient) |
| Finger replacement time | < 15 minutes |
| Durability | 10,000+ finger open-close test cycles |

**Tactile Distribution** (from the `deephand_api` hardware layout table):

| Finger | Sensor Model | Number of Taxels | Board Device Address |
|---|---|---|---|
| Thumb | PX6AX-GEN3-DP-M2826-Omega | 127 | 1 |
| Index | PX6AX-GEN3-DP-S2015-Elite | 52 | 2 |
| Middle | PX6AX-GEN3-DP-S2015-Elite | 52 | 3 |
| Ring | PX6AX-GEN3-DP-S2015-Elite | 52 | 4 |

## Comparison with Similar Dexterous Hands

| Platform | Human Scale | Direct Drive | Tri-axial Tactile | Cost |
|---|---|---|---|---|
| LEAP Hand | — | — | — | ≈ $2K |
| RUKA v2 | ✓ | — (tendon-driven) | — | — |
| ORCA Hand | ✓ | — | Optional | $6K–9K |
| Allegro | — | — | — | Expensive |
| Sharpa / Wuji | ✓ | — | Partial | Commercial closed |
| **DeepHand (MIDAS)** | ✓ | ✓ | ✓ (283 taxels) | **≈ $3K** |

---

## Repository Structure

```text
deephand/
├── deephand_api/          # Core Python API: 13-channel Dynamixel control + PaXini tactile driver, homing/calibration, Qt visualization
├── deephand_mujoco/       # MuJoCo full-hand simulation: MJCF/URDF/STL meshes, interactive/headless simulation entry, PIP-DIP closed-loop constraints
├── deephand_retargeter/   # Human hand retargeting: dex-retargeting wrapper, landmark adaptation, neutral calibration, passive coupling mode
├── deephand_teleop/       # Camera teleoperation: MediaPipe capture → retargeting → print/MuJoCo/real robot backends
└── communication_board/   # Palm communication/power board PCB: schematic, BOM, placement coordinates, STEP, Gerber, source files
```

> Hardware-side resources (Onshape editable CAD, full-hand STEP, 3MF print plates, BOM, assembly videos and guides) are available in the Parts / CAD / Assembly sections of the prototype project website midas-hand.com.

---

## Reproduction Guide: Building a DeepHand from Scratch

### Step 1: Material Procurement

**Actuators and electronics** (ROBOTIS official "MIDAS Hand Bundle", approximately $2,557.26):

| Item | Quantity |
|---|---|
| Dynamixel XM335-T323-T servo motors | 13 |
| Dynamixel starter kit (U2D2 / U2D2 power kit) | 1 |
| Robot cable X3P 180 mm | 10 |

**Tactile sensors** (PaXini "MIDAS HAND collaboration" development kit):

| Item | Quantity |
|---|---|
| PX6AX-GEN3-DP-S2015-Elite fingertip sensor (20×15×10 mm) | 3 |
| PX6AX-GEN3-DP-M2826-Omega fingertip sensor (28×26×14 mm) | 1 |
| DF53-DF53 280 mm tactile sensor connection cable | 4 |
| High-speed communication integration board (32×34 mm) | 1 |

**Structural parts**: All 3D-printed parts (download and print from Onshape CAD → STEP/3MF) + standard fasteners (the BOM lists suppliers and alternatives). For domestic replication, fasteners can be purchased from Taobao/LCSC according to the BOM, and motors and tactile sensors can also be purchased separately through ROBOTIS authorized agents and PaXini Sensing (Shenzhen).

### Step 2: 3D Printing Structural Parts

1. Download the full-hand STEP or split 3MF from the CAD section;
2. Bambu Lab series printers are recommended; the CAD video tutorial demonstrates how to copy the source CAD to your personal workspace and adjust mating surfaces according to your printer's tolerances;
3. Key mating surfaces (linkage holes, motor mounting spigots) should first be calibrated with tolerance test pieces, and deburred after printing.

### Step 3: Mechanical Assembly

Follow the assembly sequence videos in the Assembly section of the official website:

1. Single finger module assembly (index/middle/ring fingers are the same module; assembling one means mastering all three);
2. Thumb module assembly;
3. Install motors into the palm frame and wire them (X3P daisy chain);
4. Install the communication board (PCB files in `communication_board/`, including schematic PDF, BOM/CPL CSV, Gerber);
5. Full hand final assembly. The whole process takes < 3 hours once proficient.

### Step 4: Control API Installation and Debugging

```bash
git clone https://github.com/open-embodied/deephand.git
cd deephand/deephand_api

python3 -m venv .venv
source .venv/bin/activate
pip install .            # Use pip install -e . for development mode
```

Grant serial port permissions and check the adapter path:

```bash
sudo usermod -aG dialout "$USER"   # Takes effect after re-login
ls /dev/serial/by-id/*
```

**USB latency optimization (important)**: The FTDI chip (U2D2) default 16 ms USB serial latency caps the control loop at about 62.5 Hz. Install the persistent udev rule:

```bash
./setup_dynamixel_latency.sh
```

**Smoke test** (default motor IDs 0–12; use `--motors 0,1,2,3` to test a subset; do not open Dynamixel Wizard while running, as it occupies the serial port):

```bash
python examples/smoke_test.py
python -m deephand_api --help   # Subcommands for motor scan, real-time position reading, homing, tactile recalibration, etc.
```

**Minimal example**:

```python
from deephand_api import HandConfig, DeepHand
import numpy as np

config = HandConfig.load()

with DeepHand(config) as hand:
    print(hand.ping())
    print(hand.verify_models())
    hand.configure(enable_torque=True)
    hand.set_positions(np.zeros(13))
    print(hand.read_pos())
```

### Step 5: First Homing Calibration

After assembly and passing the smoke test, homing must be performed first: the motors are sequentially pushed to their respective mechanical hard limits, and the software zero point is calculated and saved using the CAD offset.

```bash
python -m deephand_api --home          # All 13 motors
# Or partial calibration: --home-thumb / --home-fingers
```

- Calibration is saved on the **host** at `~/.deephand/config.yaml` (re-homing is required when changing computers);
- When re-homing is needed: after first assembly, after replacing motor horns/linkages, after the physical relationship between the motor raw position and the joint zero point changes, and after changing the host;
- Normal program startup does not require homing every time; simply load the saved configuration.

### Step 6: Tactile Sensor Integration

The PaXini board connects via USB (usually `/dev/ttyACM0`, 921600 baud); the port is automatically detected when there is a single board.

```python
from deephand_api import HandConfig, DeepHand, PaxiniConfig, PaxiniHandSensor

hand_config = HandConfig.load()
tactile = PaxiniHandSensor(PaxiniConfig())   # Auto-detect port

with DeepHand(hand_config, tactile_sensor=tactile) as hand:
    hand.configure(enable_torque=True)
    hand.recalibrate_tactile()    # Re-zero — make sure no object is touching the sensors at this moment!
    data = hand.read_tactile()    # {finger_name: ndarray (N, 3)}, columns are [Fx, Fy, Fz], unit N
    fz = hand.read_tactile_fz()   # Normal force of each taxel
```

> **Habit requirement**: After each connection, call `recalibrate()` once in a no-contact state to reset the zero point; any contact at the moment of the call becomes the new zero point.

**Qt visualization/recording/playback tool**:

```bash
pip install ".[qt]"
python -m deephand_api.tactile.paxini_tactile_qt            # Real-time stream
python -m deephand_api.tactile.paxini_tactile_qt --csv rec.csv            # Record
python -m deephand_api.tactile.paxini_tactile_qt --replay-only --csv rec.csv  # Playback
```

**Control mode description**: The default operating mode is **5 (current-based position control)** — still targeting position, but using Goal Current as the torque limit, so it "yields" rather than pushing hard on contact, suitable for robot learning, teleoperation, and grasping. Other modes (0 current / 1 velocity / 3 position / 16 PWM) and their applicable scenarios are described in `deephand_api/README.md`. For teleoperation demos, it is recommended to disable motion planning (`profile_velocity_rad_s=None, profile_acceleration_rad_s2=None`) for maximum responsiveness.

### Step 7: MuJoCo Simulation

```bash
cd deephand/deephand_mujoco
python assets/simulate_whole_hand.py                     # Interactive viewer
python assets/simulate_whole_hand.py --no-viewer --steps 1000   # Headless smoke test
```

The three non-thumb fingers use MJCF `equality/connect` constraints to close the PIP–DIP linkage loop (no lookup tables). Assets include `assets/deephand_description/deephand_whole_hand.xml` (MJCF), `deephand_hand_urdf.urdf`, and STL meshes.

### Step 8: Camera Teleoperation

```bash
cd deephand/deephand_teleop
pip install -e ../deephand_api
pip install -e ../deephand_retargeter
pip install -e .

# See each README for the midas location; default entry for real-robot teleoperation:
midas-hand-teleop            # Hardware backend: /dev/ttyUSB0, 350 mA current limit, 50 Hz command interpolation
midas-hand-teleop --backend print    # Only print retargeted joint targets (no hardware integration)
midas-hand-teleop --show --backend print --debug-targets   # Camera overlay debugging
```

Interaction tips:

- In `--show` mode, strike the pose you want to correspond to the DeepHand zero position and press `c` to capture the neutral calibration, press `r` to clear it;
- The MuJoCo model is a right hand; left-hand input is automatically mirrored to the right-hand convention; add `--selfie` to mirror the camera image;
- The MediaPipe model `hand_landmarker.task` is automatically cached to `~/.cache/deephand_teleop/` on first run.

**Teleoperation data flow**: MediaPipe camera input → `deephand_retargeter` (vector-based retargeting, active joints only; passive DIP optionally filled via `pip_dip_lookup` lookup table) → output adapter → print / MuJoCo / real robot backend.

---

## Troubleshooting

| Symptom | Solution |
|---|---|
| Motors cannot be scanned | Check U2D2 power (motors require independent 11.1V power), daisy chain wiring, and whether the serial port is occupied by Dynamixel Wizard |
| Control frequency cannot increase | Run `setup_dynamixel_latency.sh` to reduce USB latency from 16 ms to 1 ms |
| Tactile readings drift | Call `recalibrate()` in a no-contact state to reset the zero point; check grounding and cables |
| Finger direction reversed | Joint directions follow the right-hand rule (thumb along the horn axis); re-run homing |
| Position abnormal after changing computers | Calibration is stored on the host at `~/.deephand/config.yaml`; re-run `--home` when changing machines |
| One finger damaged | Index/middle/ring fingers are the same module; replace the entire finger within 15 minutes |

---

## Research Outlook

1. **Tactile-driven manipulation intelligence**: 283 tri-axial taxels provide normal force + shear force + slip signals, making them an ideal data source for slip detection, contact state estimation, tactile SLAM, and "touch" representation learning; synchronized joint + tactile streams can directly interface with imitation learning and reinforcement learning training pipelines.
2. **Sim2Real closed loop**: The MuJoCo full-hand model includes real PIP–DIP linkage closed-loop constraints, and combined with the backdrivability of direct-drive low-impedance actuators, the contact fidelity of tactile simulation and consistency with the real robot will continue to improve, supporting "simulation training → real robot deployment" tactile policy transfer.
3. **Data collection ecosystem**: The team plans to launch a compatible exoskeleton-style data collection device to collect higher-quality multimodal dexterous manipulation data; camera teleoperation (MediaPipe, zero peripheral cost) + dual-modal (MANUS glove) pipelines provide a low-cost entry point for large-scale datasets.
4. **Body evolution directions**: Tactile coverage will extend from fingertips to finger pads and palm (supporting enveloping grasp and slip recognition), and a five-finger version is in planning; motor dynamic characteristic calibration, durability benchmarks, and assembly documentation will continue to be refined.
5. **Ecological niche**: At a price point of ≈ $3K, DeepHand is expected to become the "default end effector" for robot learning labs, much like the LEAP Hand — multiple UCLA labs, UC Berkeley BAIR, NVIDIA GEAR Lab, and Kyoto Institute of Technology have already begun integration and collaboration.
6. **Domestic substitution roadmap**: Actuators can explore domestic integrated joint modules to replace the XM335; tactile sensing can interface with domestic tri-axial tactile solutions such as PaXini, Tashan Technology, and Bluepoint Touch; the communication board PCB files are fully open, allowing independent board redesign to further reduce costs.

---

## Acknowledgments and License

- Prototype project: **MIDAS Hand** — UCLA RoMeLa (Prof. Dennis Hong's team), authors: Alvin Zhu*, Mingzhu Zhu*, Beom Jun Kim*, Quanyou Wang*, Jose Victor S. H. Ramos*, Dennis Hong (*equal contribution)
- Prototype paper: [arXiv:2607.14487](https://arxiv.org/abs/2607.14487) · Prototype website: [midas-hand.com](https://midas-hand.com) · Prototype GitHub: [midas-hand-org](https://github.com/midas-hand-org)
- This repository is a one-to-one replica Chinese community edition (renamed DeepHand), with code and hardware design logic consistent with upstream; it follows the upstream **MIT License**, and each subdirectory's LICENSE has been retained with original attribution noted.
- For citation, please prioritize the upstream MIDAS Hand paper and repository.
（AI生成）
