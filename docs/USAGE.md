# Usage Guide

## Getting Started

### First Time Setup

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Environment**
   ```bash
   cp .env.example .env
   # Edit .env and add your Gemini API key
   ```

3. **Run the Application**
   ```bash
   streamlit run app.py
   ```

4. **Open in Browser**
   - The app will automatically open at `http://localhost:8501`
   - If not, manually navigate to that URL

---

## Using PPT Controller

### Setup

1. Navigate to "PPT Controller" in the sidebar
2. Open your PowerPoint presentation
3. Check "Start Webcam" checkbox
4. Position your hand in the camera view

### Controlling Presentations

- **Navigate Slides**: Use index/middle finger gestures
- **Start Presentation**: Use two-finger gesture
- **Stop Presentation**: Use pinky gesture

### Best Practices

- Open PowerPoint before starting the controller
- Ensure PowerPoint window is in focus
- Practice gestures before your presentation
- Keep hand movements smooth and deliberate

---

## Using Smartboard

### Setup

1. Navigate to "Smartboard" in the sidebar
2. Check "Run" checkbox
3. Position your hand in the camera view

### Drawing

1. **Start Drawing**: Extend only your index finger
2. **Move Your Hand**: Draw shapes and lines
3. **Stop Drawing**: Change finger configuration

### Creating Circles

1. **Open Both Hands**: Extend all fingers on both hands
2. **Position Fingers**: Place index fingers where you want the circle
3. **Adjust Size**: Move hands closer/farther to change radius
4. **Finalize**: Close fingers to create the circle

### Moving Circles

1. **Select Circle**: Use three-finger gesture over a circle
2. **Drag**: Move your hand to reposition
3. **Release**: Open all fingers to place the circle

### Solving Math Problems

1. **Draw Problem**: Use drawing gesture to write math problem
2. **Trigger AI**: Use pinky gesture
3. **View Solution**: Check the "AI Answer" panel on the right

### Erasing

1. **Erase Gesture**: Extend only your thumb
2. **Hold**: Keep the gesture for 1 full second
3. **Confirm**: Canvas will clear

---

## Tips and Tricks

### For Better Hand Detection

- **Lighting**: Use bright, even lighting
- **Background**: Solid, contrasting background works best
- **Camera Position**: Place camera at eye level
- **Hand Position**: Keep hand 30-60cm from camera

### For Accurate Gestures

- **Clear Movements**: Make distinct, deliberate gestures
- **Hold Steady**: Hold gestures for a moment
- **Wait for Cooldown**: Allow 0.5 seconds between gestures
- **Practice**: Try gestures before important use

### For AI Math Solver

- **Clear Writing**: Draw numbers and symbols clearly
- **Good Contrast**: Use dark lines on light background
- **Proper Spacing**: Space out elements of the problem
- **Supported Problems**: 
  - Arithmetic calculations
  - Algebraic equations
  - Circle area/perimeter (draw circle, write A or P)
  - Matrix operations

---

## Common Workflows

### Presentation Workflow

1. Prepare PowerPoint presentation
2. Start the application
3. Navigate to PPT Controller
4. Start webcam
5. Open PowerPoint
6. Use gestures to control presentation

### Teaching Workflow

1. Start the application
2. Navigate to Smartboard
3. Start webcam
4. Draw concepts and diagrams
5. Solve math problems with AI
6. Erase and repeat

### Math Problem Solving

1. Draw the math problem clearly
2. Use pinky gesture to solve
3. Review AI solution
4. Erase and try another problem

---

## Keyboard Shortcuts

While the application is focused:

- **Ctrl+C**: Stop the application
- **F5**: Refresh the page
- **Ctrl+Shift+R**: Clear cache and refresh

---

## Performance Optimization

### If Experiencing Lag

1. **Close Other Applications**: Free up system resources
2. **Reduce Camera Resolution**: Edit `.env` file:
   ```env
   CAMERA_WIDTH=640
   CAMERA_HEIGHT=480
   ```
3. **Lower Detection Confidence**: Edit `config/settings.py`
4. **Use Better Lighting**: Reduces processing overhead

### If Gestures Are Slow to Respond

1. **Check Cooldown Settings**: In `config/settings.py`
2. **Improve Lighting**: Better detection = faster response
3. **Reduce Background Clutter**: Simpler scenes process faster

---

## Saving Your Work

### Screenshots (Manual)

1. Use your OS screenshot tool:
   - **Windows**: Win + Shift + S
   - **macOS**: Cmd + Shift + 4
   - **Linux**: Print Screen

### Future Feature

- Automatic save functionality coming in future updates

---

## Troubleshooting

See [README.md](../README.md#troubleshooting) for detailed troubleshooting guide.

---

## Advanced Usage

### Custom Gesture Thresholds

Edit `config/settings.py`:

```python
# Adjust these values to fine-tune gesture detection
FINGER_EXTENDED_ANGLE = 50.0  # Lower = more sensitive
FINGER_CLOSED_ANGLE = 90.0    # Higher = more sensitive
GESTURE_COOLDOWN = 0.5        # Seconds between gestures
```

### Custom Camera Settings

Edit `.env`:

```env
CAMERA_INDEX=0        # Try 1, 2, etc. for different cameras
CAMERA_WIDTH=1280     # Adjust resolution
CAMERA_HEIGHT=720
```

### Logging

View logs for debugging:

```bash
# Windows
type logs\app.log

# macOS/Linux
tail -f logs/app.log
```

Adjust log level in `.env`:

```env
LOG_LEVEL=DEBUG  # DEBUG, INFO, WARNING, ERROR
```
