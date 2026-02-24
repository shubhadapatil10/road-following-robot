# Road-Following Robot

A fully autonomous road-following robot built in CoppeliaSim using computer vision and proportional control.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green.svg)
![CoppeliaSim](https://img.shields.io/badge/CoppeliaSim-4.6+-orange.svg)

## Overview

This project implements an autonomous mobile robot that follows a predefined road/path using real-time image processing. The robot uses a vision sensor to detect the road, calculates the deviation from the center, and applies proportional control to steer back on track.

### Key Features

- **Real-time vision processing** - Captures and processes images at each simulation step
- **Proportional steering control** - Smooth path following using P-controller
- **Multi-robot support** - Handles up to 5 robots simultaneously
- **Edge case handling** - Safely stops when no road is detected

## How It Works

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│  Vision Sensor  │────▶│  Image Processing │────▶│  Steering Calc  │
│  (RGB Camera)   │     │  (Threshold)      │     │  (P-Control)    │
└─────────────────┘     └──────────────────┘     └────────┬────────┘
                                                          │
┌─────────────────┐     ┌──────────────────┐              │
│  Motor Control  │◀────│  Speed Adjust    │◀─────────────┘
│  (L/R Wheels)   │     │  (Differential)  │
└─────────────────┘     └──────────────────┘
```

### Algorithm

1. **Image Acquisition**: Capture RGB image from robot's vision sensor
2. **Preprocessing**: Convert to grayscale and apply binary thresholding
3. **Road Detection**: Find centroid of white pixels (road region)
4. **Deviation Calculation**: Compare road center with image center
5. **Proportional Control**: Calculate steering angle using P-gain
6. **Differential Drive**: Adjust left/right wheel speeds for steering

## Technologies

- **Python 3.8+** - Core programming language
- **OpenCV** - Image processing and computer vision
- **NumPy** - Array operations and numerical computing
- **CoppeliaSim** - Robot simulation environment
- **ZMQ Remote API** - Communication with simulator

## Project Structure

```
road-following-robot/
├── main.py          # Entry point - simulation setup and main loop
├── robot.py         # Robot class with vision and control logic
├── constants.py     # Robot parameters and configuration
├── requirements.txt # Python dependencies
└── README.md
```

## Installation

### Prerequisites

1. Install [CoppeliaSim](https://www.coppeliarobotics.com/) (v4.6+)
2. Python 3.8 or higher

### Setup

```bash
# Clone the repository
git clone https://github.com/shubhadapatil10/road-following-robot.git
cd road-following-robot

# Install dependencies
pip install -r requirements.txt
```

## Usage

1. Open CoppeliaSim and load a scene with Pioneer P3DX robots on a road/track
2. Run the Python script:

```bash
python main.py
```

3. The robots will automatically start following the road

## Configuration

Edit `constants.py` to adjust robot parameters:

```python
NUM_ROBOT = 5          # Number of robots to control
def_speed = 1.2        # Default motor speed
wheel_radius = 0.0975  # Wheel radius in meters
```

In `robot.py`, you can tune the control parameters:

```python
base_speed = 5         # Base forward speed
proportional_gain = 0.1  # P-gain for steering
```

## Technical Details

### Proportional Control

The steering angle is calculated using proportional control:

```python
deviation = road_center - image_center
steering_angle = deviation * proportional_gain
```

### Differential Drive

Steering is achieved by adjusting wheel speeds:

```python
left_speed = base_speed - steering
right_speed = base_speed + steering
```

## Robot Platform

- **Model**: Pioneer P3DX
- **Sensors**: Vision sensor (RGB camera)
- **Actuators**: Two DC motors (differential drive)

## Author

**Shubhada Patil**
M.Sc. Mechatronics | Universität Siegen

- LinkedIn: [shubhadapatil10](https://linkedin.com/in/shubhadapatil10)
- GitHub: [shubhadapatil10](https://github.com/shubhadapatil10)

## License

MIT License - feel free to use this code for your projects!
