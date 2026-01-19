# Hand Tracking Control System

A standalone application for real-time hand gesture tracking with servo control capabilities.

## Features

- **Real-time Hand Tracking**: Uses MediaPipe for accurate hand landmark detection
- **Servo Control**: Controls pan/tilt servos via Arduino based on index finger position
- **Adaptive Lighting**: Automatically adjusts for different lighting conditions
- **Performance Metrics**: Tracks FPS, latency, confidence, and lighting conditions
- **Data Visualization**: Generates comprehensive performance graphs and tables
- **Demo Mode**: Works without Arduino for testing

## Requirements

- Python 3.8+
- Webcam
- Arduino (optional, for servo control)

## Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

## Usage

### Run the Hand Tracking System

```bash
python hand_tracking_control.py
```

### Interactive Setup

The application will prompt you for:

1. **Camera Index**: 
   - `0` for built-in webcam
   - `1` for external camera

2. **Arduino Port**: 
   - Windows: `COM3`, `COM4`, etc.
   - Linux/Mac: `/dev/ttyUSB0`, `/dev/ttyACM0`, etc.
   - Leave empty for demo mode (no Arduino)

3. **Adaptive Lighting**: 
   - `y` to enable automatic lighting adjustment
   - `n` to disable

### Controls

- **Move Index Finger**: Controls servo pan/tilt angles
- **Press 'q'**: Quit application
- **Press 's'**: Save performance metrics and graphs

## Arduino Setup

### Required Hardware

- Arduino Uno/Nano/Mega
- 2x Servo motors (pan and tilt)
- Power supply for servos

### Arduino Code

```cpp
#include <Servo.h>

Servo panServo;
Servo tiltServo;

void setup() {
  Serial.begin(9600);
  panServo.attach(9);   // Pan servo on pin 9
  tiltServo.attach(10); // Tilt servo on pin 10
}

void loop() {
  if (Serial.available() > 0) {
    String data = Serial.readStringUntil('\\n');
    int commaIndex = data.indexOf(',');
    
    if (commaIndex > 0) {
      int panAngle = data.substring(0, commaIndex).toInt();
      int tiltAngle = data.substring(commaIndex + 1).toInt();
      
      panServo.write(panAngle);
      tiltServo.write(tiltAngle);
    }
  }
}
```

### Wiring

```
Arduino Pin 9  -> Pan Servo Signal
Arduino Pin 10 -> Tilt Servo Signal
Arduino GND    -> Servo GND
External 5V    -> Servo VCC (use external power for servos)
```

## Performance Metrics

The system tracks and visualizes:

- **FPS**: Frames per second
- **Latency**: Processing time per frame
- **Confidence**: Hand detection confidence
- **Lighting**: Ambient brightness levels

### Saved Data

All performance data is saved to `performance_data/` directory:

- `performance_report_*.png`: Graphs of all metrics
- `metrics_data_*.csv`: Raw metric data
- `performance_summary_*.csv`: Summary statistics
- `lighting_comparison_*.csv`: Performance by lighting condition
- `summary_tables_*.png`: Visual summary tables

## Configuration

Edit the `HandTrackingSystem` class initialization in `hand_tracking_control.py`:

```python
tracking_system = HandTrackingSystem(
    camera_index=0,                    # Camera index
    port_com='COM3',                   # Arduino port
    min_detection_confidence=0.7,      # Detection threshold
    min_tracking_confidence=0.6,       # Tracking threshold
    adaptive_lighting=True,            # Enable adaptive lighting
    resolution=(640, 480)              # Camera resolution
)
```

## Troubleshooting

### Camera Not Found

```bash
# Try different camera indices
python hand_tracking_control.py
# Enter: 1, 2, or 3
```

### Arduino Connection Failed

- Check COM port in Device Manager (Windows)
- Ensure Arduino drivers are installed
- Verify baud rate is 9600
- Run in demo mode (leave port empty)

### Low FPS

- Reduce camera resolution
- Disable adaptive lighting
- Close other applications
- Use better lighting

### Hand Not Detected

- Ensure good lighting
- Keep hand within camera frame
- Adjust detection confidence
- Check camera focus

## Performance Optimization

### For Better FPS

1. Lower resolution: `resolution=(320, 240)`
2. Reduce detection confidence: `min_detection_confidence=0.5`
3. Disable adaptive lighting: `adaptive_lighting=False`

### For Better Accuracy

1. Higher resolution: `resolution=(1280, 720)`
2. Increase confidence: `min_detection_confidence=0.8`
3. Enable adaptive lighting: `adaptive_lighting=True`
4. Use consistent lighting

## Technical Details

### Hand Tracking

- Uses MediaPipe Hands solution
- Detects 21 hand landmarks
- Tracks index finger tip for servo control
- Moving average filter for smooth servo movement

### Servo Control

- Pan angle: Mapped from X position (0-180°)
- Tilt angle: Mapped from Y position (0-180°)
- Update interval: 50ms (20Hz)
- Minimum change threshold: 1°

### Adaptive Lighting

- **Low Light (< 80)**: CLAHE equalization
- **Normal Light (80-200)**: No adjustment
- **Bright Light (> 200)**: Brightness reduction

## License

MIT License

## Credits

- MediaPipe by Google
- OpenCV
- PySerial
- Matplotlib
- Pandas
