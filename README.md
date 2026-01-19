# Gesture Control Smart Board System

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**A unified desktop application for touchless gesture control** - Control presentations, draw, and track hand movements with real-time hand gesture recognition.

## 🚀 Quick Start

```powershell
# Setup (first time only)
.\setup.ps1

# Run the application
.\run_unified.ps1
```

Or manually:
```bash
python main_app.py
```

---

## ✨ Features

### 🎤 PPT Controller Mode
- Control PowerPoint presentations with hand gestures
- Previous/Next slide navigation
- Start/Stop slideshow
- Real-time gesture feedback

### 🎨 Smartboard Mode
- Draw with your index finger
- Create circles with both hands
- AI-powered math problem solver (Google Gemini)
- Erase and clear canvas with gestures

### 🎯 Hand Tracking Mode
- Real-time servo angle control (pan/tilt)
- Arduino integration (optional)
- Performance metrics display
- Index finger position tracking

---

## 🤚 Gesture Guide

### PPT Controller
| Gesture | Action |
|---------|--------|
| 👈 Index finger flick | Previous slide |
| 👉 Middle finger flick | Next slide |
| ▶️ Two fingers extended | Start slideshow |
| ⏹️ Pinky extended | Stop slideshow |

### Smartboard
| Gesture | Action |
|---------|--------|
| ✏️ Index finger only | Draw |
| 🗑️ Thumb only (hold 1s) | Erase all |
| ⭕ Both hands open | Create circle |
| 🔄 Three fingers | Move circle |

### Hand Tracking
| Gesture | Action |
|---------|--------|
| 🎯 Move index finger | Control pan/tilt angles |

---

## 📋 Requirements

- Python 3.8 or higher
- Webcam
- (Optional) Arduino for servo control
- (Optional) Google Gemini API key for AI math solver

---

## 🔧 Installation

### 1. Clone Repository

```bash
git clone <repository-url>
cd gesture-control-smart-board-system
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
# Copy template
cp .env.example .env

# Edit .env and add your Gemini API key (for Smartboard AI)
# GEMINI_API_KEY=your_api_key_here
```

Get your Gemini API key from: [Google AI Studio](https://makersuite.google.com/app/apikey)

---

## 🎮 Usage

### Launch Application

```powershell
.\run_unified.ps1
```

### Using the Application

1. **Select Mode** - Choose PPT Controller, Smartboard, or Hand Tracking
2. **Start Camera** - Click "▶ Start Camera" button
3. **Use Gestures** - Follow the gesture guide in the control panel
4. **Switch Modes** - Change modes anytime without restarting

### Mode-Specific Features

**PPT Controller:**
- Open PowerPoint presentation
- Use gestures to navigate slides
- Last action displayed in control panel

**Smartboard:**
- Draw freehand with index finger
- Create circles with both hands
- Click "🧮 Solve Math" to analyze drawings with AI
- Click "🗑️ Clear Canvas" to erase

**Hand Tracking:**
- Move index finger to control servo angles
- Pan/Tilt angles displayed in real-time
- Optional Arduino connection for physical servos

---

## 📁 Project Structure

```
gesture-control-smart-board-system/
├── main_app.py                 # Main unified application
├── run_unified.ps1             # Quick launch script
├── setup.ps1                   # Setup script
├── requirements.txt            # Dependencies
├── .env.example                # Environment template
│
├── config/                     # Configuration
│   └── settings.py
│
├── src/                        # Source code
│   ├── core/                   # Hand detection & gestures
│   ├── controllers/            # PPT controller
│   ├── smartboard/             # Canvas, drawing, AI
│   ├── utils/                  # Utilities
│   └── gui/                    # GUI components
│
├── assets/                     # Images and resources
└── docs/                       # Documentation
```

---

## ⚙️ Configuration

Edit `.env` file:

```env
# Required for Smartboard AI solver
GEMINI_API_KEY=your_api_key_here

# Camera settings
CAMERA_INDEX=0
CAMERA_WIDTH=640
CAMERA_HEIGHT=480

# Logging
LOG_LEVEL=INFO
```

Edit `config/settings.py` for advanced settings:
- Detection confidence thresholds
- Gesture sensitivity
- Drawing colors
- Performance tuning

---

## 🐛 Troubleshooting

### Camera Not Starting
- Check camera index in `.env` (try 0, 1, 2)
- Ensure camera is not used by another application
- Check camera permissions

### Gestures Not Detected
- Ensure good lighting conditions
- Keep hand within camera frame
- Adjust detection confidence in `config/settings.py`

### AI Solver Not Working
- Verify Gemini API key in `.env`
- Check internet connection
- Ensure API quota not exceeded

### Low Performance
- Reduce camera resolution in `.env`
- Close other applications
- Lower detection confidence

---

## 🎯 Key Advantages

✅ **Unified Application** - All features in one place  
✅ **Hand Tracking Core** - Gesture recognition for everything  
✅ **Instant Mode Switching** - No restart needed  
✅ **Native Performance** - Fast desktop application  
✅ **Offline Capable** - Works without internet (except AI)  
✅ **Single Camera** - Shared across all modes  

---

## 🔬 Technical Details

- **GUI Framework**: Tkinter (built-in Python)
- **Computer Vision**: OpenCV + MediaPipe + CVZone
- **Hand Detection**: MediaPipe Hands (21 landmarks)
- **AI Integration**: Google Gemini API
- **Threading**: Separate thread for video processing
- **Performance**: 25-30 FPS typical

---

## 📚 Additional Documentation

- [Gesture Reference](docs/GESTURES.md) - Detailed gesture guide
- [Hand Tracking Setup](docs/HAND_TRACKING.md) - Arduino wiring and setup
- [Usage Guide](docs/USAGE.md) - Detailed usage instructions
- [Quick Start](docs/QUICK_START.md) - Getting started guide

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

## 📄 License

MIT License - See LICENSE file for details

---

## 🙏 Acknowledgments

- [MediaPipe](https://google.github.io/mediapipe/) - Hand tracking
- [CVZone](https://github.com/cvzone/cvzone) - Computer vision utilities
- [OpenCV](https://opencv.org/) - Image processing
- [Google Gemini](https://ai.google.dev/) - AI integration

---

## 📧 Support

For issues and questions:
- Check [Troubleshooting](#-troubleshooting) section
- Review documentation in `docs/` folder
- Check logs in `logs/app.log`

---

**Made with ❤️ using Python, Tkinter, OpenCV, and MediaPipe**
