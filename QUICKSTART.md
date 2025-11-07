# Quick Start Guide

## Installation

### Step 1: Install Python
Make sure you have Python 3.8 or higher installed (Python 3.13 supported):
```bash
python3 --version
```

**Note**: On macOS/Linux, use `python3` command. On Windows, you may use `python`.

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

**Note**: On first run, DeepFace will automatically download required models. This may take a few minutes and requires an internet connection.

### Step 3: Run the Demo
```bash
python3 demo.py
```

**Note**: Use `python3` on macOS/Linux. On Windows, you may use `python`.

## Usage

### Basic Usage
1. Run `python3 demo.py`
2. Allow camera access when prompted
3. Position your face in front of the camera
4. Watch as emotions are detected in real-time
5. Press 'q' to quit
6. Press 'r' to reset emotion history

### Understanding the Display

The demo shows:
- **Face Bounding Box**: Green rectangle around detected face
- **Dominant Emotion**: Label above face (e.g., "happy: 85.3%")
- **Emotion Bars**: Top 5 emotions with confidence scores
- **Statistics**: Average emotions over last 100 frames (bottom left)
- **FPS**: Frames per second (bottom left)

### Testing Different Emotions

Try expressing different emotions to see detection:
- **Happy**: Smile broadly
- **Sad**: Frown or look down
- **Angry**: Scowl or frown intensely
- **Surprise**: Open eyes wide, raise eyebrows
- **Fear**: Look worried or anxious
- **Neutral**: Keep a calm, expressionless face

## Troubleshooting

### Camera Not Working
- Make sure no other application is using the camera
- Check camera permissions in system settings
- Try a different camera if available

### Slow Performance
- Close other applications to free up resources
- Reduce camera resolution in code if needed
- Ensure good lighting for better face detection

### Model Download Issues
- Ensure you have an internet connection
- Check firewall settings
- Models are downloaded to `.keras/` directory

### No Face Detected
- Ensure good lighting
- Face the camera directly
- Remove obstructions (masks, hands, etc.)
- Move closer to the camera

## Customization

### Adjust Detection Sensitivity
Edit `emotion_detector.py`:
```python
faces = self.face_cascade.detectMultiScale(
    gray, 
    scaleFactor=1.1,  # Adjust for sensitivity
    minNeighbors=5,   # Adjust for accuracy
    minSize=(30, 30)  # Minimum face size
)
```

### Change Display Options
Edit `demo.py` to modify:
- Frame rate display
- Statistics display
- Emotion bar count
- Colors and fonts

### Add Custom Actions
Use `action_mapper.py` as a template to add custom emotion-triggered actions.

## Next Steps

1. Read the full documentation in `docs/` directory
2. Explore `emotion_detector.py` to understand detection logic
3. Review `action_mapper.py` for action mapping examples
4. Check `docs/SEMINAR.md` for presentation guidance

## Support

For issues or questions:
1. Check the documentation in `docs/` directory
2. Review error messages in the console
3. Ensure all dependencies are installed correctly

