# Arduino Ultrasonic Radar

A real-time ultrasonic radar built with an Arduino, an HC-SR04 ultrasonic sensor, and an SG90 servo motor. The Arduino scans from 15° to 165° and sends angle/distance measurements to a Python application, which displays the detected objects on a radar-style interface.

![Radar Preview](https://img.shields.io/badge/Status-Working-brightgreen)
![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Arduino](https://img.shields.io/badge/Arduino-UNO-blue)


<img width="720" height="813" alt="WhatsApp Image 2026-11-27 at 11 10 44 PM" src="https://github.com/user-attachments/assets/ab4b9f82-a406-4bd8-a830-d61d79f1c961" />



## Features

- 15° to 165° servo sweep
- Real-time HC-SR04 distance measurement
- Live radar visualization using Pygame
- Distance measurements up to 200 cm
- Serial communication at 9600 baud
- Automatic demo mode when the Arduino is disconnected
- Object detection display with fading detections
- Adjustable maximum radar range

## Components

| Component | Quantity |
|---|---:|
| Arduino Uno | 1 |
| HC-SR04 ultrasonic sensor | 1 |
| SG90 servo motor | 1 |
| Jumper wires | Several |
| External 5V power supply | 1, optional |

> **Note:** An external regulated 5V supply may be preferable when powering the servo and Arduino together. Do not power the servo directly from the Arduino board if it draws too much current.

## Hardware Connections

### SG90 Servo

| Servo Pin | Arduino |
|---|---|
| Signal | D9 |
| VCC / Red | 5V |
| GND / Brown or Black | GND |

### HC-SR04 Sensor

| HC-SR04 Pin | Arduino |
|---|---|
| TRIG | D10 |
| ECHO | D11 |
| VCC | 5V |
| GND | GND |

```text
HC-SR04                         Arduino Uno
+--------+                      +------------+
| VCC    |----------------------| 5V         |
| TRIG   |----------------------| D10        |
| ECHO   |----------------------| D11        |
| GND    |----------------------| GND        |
+--------+                      +------------+

SG90 Servo                     Arduino Uno
+--------+                      +------------+
| Signal |----------------------| D9         |
| VCC    |----------------------| 5V         |
| GND    |----------------------| GND        |
+--------+                      +------------+
```

Use a common ground connection between the Arduino, servo, and ultrasonic sensor.

## How It Works

1. The servo motor moves from 15° to 165°.
2. The HC-SR04 sensor sends an ultrasonic pulse.
3. It measures the echo return time.
4. The Arduino calculates the object distance in centimeters.
5. The Arduino sends data in this format:

```text
angle,distance_cm
```

Example:

```text
90,42
91,40
92,200
```

A distance of `200` indicates no object within the Arduino's configured measurement limit.

## Project Structure

```text
arduino-ultrasonic-radar/
├── radar.py
├── README.md
└── sketch_nov27a/
    └── sketch_nov27a.ino
```

| File | Description |
|---|---|
| `radar.py` | Pygame radar visualization and serial reader |
| `sketch_nov27a/sketch_nov27a.ino` | Arduino servo control and HC-SR04 measurement |

## Arduino Setup

1. Install the Arduino IDE.
2. Open `sketch_nov27a/sketch_nov27a.ino`.
3. Connect the Arduino to the computer using USB.
4. Select your Arduino board and COM port from **Tools**.
5. Upload the sketch.
6. Close Arduino Serial Monitor so the Python application can access the serial port.

### Servo Library

The Arduino sketch uses the standard `Servo.h` library. It is included with the Arduino IDE, so no additional library installation is required.

## Python Setup

Python 3.8 or newer is recommended.

### Windows

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install pyserial pygame
python radar.py
```

### Linux or macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
pip install pyserial pygame
python3 radar.py
```

## Configure the Serial Port

Edit the configuration at the top of `radar.py`:

```python
SERIAL_PORT = "COM3"
BAUD_RATE = 9600
MAX_RANGE_CM = 100
```

Replace `COM3` with the port assigned to the Arduino.

Examples:

- Windows: `COM3`
- Linux: `/dev/ttyUSB0` or `/dev/ttyACM0`
- macOS: `/dev/cu.usbmodem...`

You can find the Arduino port in the Arduino IDE under **Tools > Port**.

If no Arduino is detected, `radar.py` enters demo mode and displays a simulated sweep.

## Running the Radar

1. Upload the Arduino sketch.
2. Keep the Arduino connected to the computer.
3. Close the Arduino Serial Monitor.
4. Run:

```bash
python radar.py
```

Press **Escape** or close the Pygame window to exit.

## Configuration

### Arduino

In `sketch_nov27a.ino`, these values control the scan:

```cpp
const int minAngle = 15;
const int maxAngle = 165;
const int maxDistanceCm = 200;
```

### Python Display

In `radar.py`, these values control the visualization:

```python
MAX_RANGE_CM = 100
WIDTH, HEIGHT = 900, 540
BAUD_RATE = 9600
```

Change `MAX_RANGE_CM` to match the radar range you want to display.

## Troubleshooting

### The Python program cannot open the serial port

- Make sure Arduino Serial Monitor is closed.
- Confirm that `SERIAL_PORT` matches the Arduino port.
- Disconnect and reconnect the Arduino.
- On Linux, add the required serial permissions:

```bash
sudo usermod -aG dialout "$USER"
```

Log out and back in after changing your groups.

### The servo moves but no objects appear

- Verify the HC-SR04 `TRIG` and `ECHO` pins.
- Check the sensor's power and ground connections.
- Make sure the sensor is facing forward and is unobstructed.
- Inspect the Arduino serial output for `angle,distance` values.

### The servo jitters or resets

- Use a separate 5V supply for the servo if possible.
- Share a common ground between both power sources.
- Check servo voltage and wiring.

### The screen is too large or too small

Change the display dimensions in `radar.py`:

```python
WIDTH, HEIGHT = 900, 540
```

## Serial Protocol

The Arduino continuously sends one measurement per line:

```text
<angle>,<distance>
```

| Field | Range | Description |
|---|---:|---|
| Angle | 15–165 | Servo position in degrees |
| Distance | 0–200 | Distance in centimeters |

## Safety Notes

- Do not bend or overload the servo arm.
- Keep fingers and cables away from moving parts.
- Test the circuit before mounting the sensor permanently.
- Use a regulated power supply for the servo.

## License

No license is currently specified. If you want others to use or modify this project, consider adding an open-source license such as the MIT License.

## Author

Created by [Ahmad Khaled](https://github.com/Ahmad-Khaled2008).
