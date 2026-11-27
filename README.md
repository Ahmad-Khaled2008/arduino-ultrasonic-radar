cd C:\Users\win11\Desktop\Radar

Set-Content -Path .\README.md -Value @'
# Arduino Ultrasonic Servo Radar

Real-time ultrasonic radar system using an Arduino UNO, HC-SR04 ultrasonic sensor, and SG90 servo motor with a live radar display in Python (`pygame` + `pyserial`).

## Hardware Connections
- **Servo Motor (SG90):** Signal -> `D9`, VCC -> `5V`, GND -> `GND`
- **HC-SR04 Ultrasonic:** `TRIG` -> `D10`, `ECHO` -> `D11`, `VCC` -> `5V`, `GND` -> `GND`

## Setup & Run
1. Upload the Arduino sketch (`sketch_nov27a.ino`) using the Arduino IDE and close **Serial Monitor**.
2. Install Python dependencies:
   ```bash
   pip install pyserial pygame