# Quick Start Scripts

This directory contains quick start scripts for different features of the Gesture Control Smart Board System.

## Available Scripts

### 1. Main Application (Streamlit)

**Windows (PowerShell)**:
```powershell
.\run_app.ps1
```

**Linux/Mac (Bash)**:
```bash
./run_app.sh
```

**Manual**:
```bash
streamlit run app.py
```

**Features**:
- Home page with system overview
- PPT Controller for presentation control
- Smartboard for drawing and AI math solving

---

### 2. Hand Tracking Control System

**Windows (PowerShell)**:
```powershell
.\run_hand_tracking.ps1
```

**Linux/Mac (Bash)**:
```bash
./run_hand_tracking.sh
```

**Manual**:
```bash
python hand_tracking_control.py
```

**Features**:
- Real-time hand gesture tracking
- Servo control via Arduino
- Performance metrics and visualization
- Adaptive lighting adjustment

---

## Setup

### First Time Setup

```powershell
# Run setup script
.\setup.ps1

# Or manually:
pip install -r requirements.txt
cp .env.example .env
# Edit .env and add your Gemini API key
```

### Environment Configuration

Edit `.env` file:

```env
# Required for Smartboard AI solver
GEMINI_API_KEY=your_api_key_here

# Camera settings
CAMERA_INDEX=0
CAMERA_WIDTH=1280
CAMERA_HEIGHT=720

# Logging
LOG_LEVEL=INFO
```

---

## Which Application Should I Use?

### Use **Main Application** (`app.py`) if you want:
- ✅ Control PowerPoint presentations with gestures
- ✅ Draw on a virtual smartboard
- ✅ Solve math problems with AI
- ✅ Web-based interface (Streamlit)
- ✅ No Arduino required

### Use **Hand Tracking Control** (`hand_tracking_control.py`) if you want:
- ✅ Control physical servos/motors with hand movements
- ✅ Real-time pan/tilt tracking
- ✅ Performance metrics and analysis
- ✅ Arduino integration
- ✅ Standalone desktop application

---

## Troubleshooting

### Camera Not Working

```bash
# Test different camera indices
# In .env file, try:
CAMERA_INDEX=0  # Built-in camera
CAMERA_INDEX=1  # External camera
```

### Import Errors

```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

### Streamlit Not Found

```bash
pip install streamlit
```

### Arduino Not Connecting

- Check COM port in Device Manager (Windows)
- Try different ports: COM3, COM4, etc.
- Ensure Arduino drivers are installed
- Use demo mode (leave port empty)

---

## Documentation

- [README.md](../README.md) - Main documentation
- [GESTURES.md](GESTURES.md) - Gesture reference guide
- [USAGE.md](USAGE.md) - Detailed usage instructions
- [HAND_TRACKING.md](HAND_TRACKING.md) - Hand tracking system docs

---

## Support

For issues and questions:
- Check documentation in `docs/` folder
- Review troubleshooting sections
- Check logs in `logs/app.log`
