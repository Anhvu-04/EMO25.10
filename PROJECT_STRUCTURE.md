# Project Structure

## Emotion-Aware Interfaces (EMO25.10)

```
interaction-design/
│
├── README.md                 # Main project documentation
├── QUICKSTART.md            # Quick start guide
├── PROJECT_STRUCTURE.md     # This file
├── requirements.txt         # Python dependencies
├── .gitignore              # Git ignore rules
│
├── emotion_detector.py      # Core emotion detection module
├── demo.py                  # Demo application
├── action_mapper.py         # Emotion-to-action mapping example
│
└── docs/                    # Documentation directory
    ├── SEMINAR.md          # Seminar presentation guide
    ├── requirements.md     # System requirements
    ├── principles.md       # Design principles
    ├── actions.md          # Emotion-triggered actions
    ├── mapping.md          # Emotion-to-action mapping
    └── flows.md            # User interaction flows
```

## File Descriptions

### Core Application Files

#### `emotion_detector.py`
- **Purpose**: Core emotion detection functionality
- **Key Classes**: `EmotionDetector`
- **Features**:
  - Face detection using OpenCV
  - Emotion analysis using DeepFace
  - Emotion history tracking
  - Statistics calculation
  - Visual feedback drawing

#### `demo.py`
- **Purpose**: Demo application for real-time emotion detection
- **Features**:
  - Webcam integration
  - Real-time emotion detection
  - Visual feedback display
  - Statistics tracking
  - User controls (quit, reset)

#### `action_mapper.py`
- **Purpose**: Example implementation of emotion-to-action mapping
- **Key Classes**: `EmotionActionMapper`, `ActionExecutor`
- **Features**:
  - Emotion-to-action mapping logic
  - Action execution framework
  - Pattern detection
  - Example action handlers

### Documentation Files

#### `docs/SEMINAR.md`
- Seminar presentation structure
- Key points for each section
- Technical implementation overview
- Discussion points
- Q&A preparation

#### `docs/requirements.md`
- System requirements (hardware/software)
- Functional requirements
- Non-functional requirements
- Technical constraints
- Future enhancements

#### `docs/principles.md`
- Design principles for emotion-aware interfaces
- Implementation principles
- Best practices
- Ethical considerations

#### `docs/actions.md`
- Action categories
- Specific actions per emotion
- Action implementation strategy
- Action execution framework
- Best practices

#### `docs/mapping.md`
- Emotion-to-action mapping strategies
- Emotion characteristics
- Mapping rules
- Confidence-based mapping
- Duration-based mapping
- Context-aware mapping

#### `docs/flows.md`
- User interaction flows
- State diagrams
- Interaction scenarios
- Performance considerations
- Error handling flows

## Architecture

```
┌─────────────────────────────────────────┐
│           Camera Feed (Webcam)          │
└─────────────────┬───────────────────────┘
                  │
                  ↓
┌─────────────────────────────────────────┐
│      Face Detection (OpenCV)            │
│      - Haar Cascade Classifier          │
└─────────────────┬───────────────────────┘
                  │
                  ↓
┌─────────────────────────────────────────┐
│     Emotion Analysis (DeepFace)         │
│     - Deep Learning Model               │
│     - 7 Emotion Classes                 │
└─────────────────┬───────────────────────┘
                  │
                  ↓
┌─────────────────────────────────────────┐
│      Emotion Data Processing            │
│      - Confidence Scores                │
│      - History Tracking                 │
│      - Statistics Calculation           │
└─────────────────┬───────────────────────┘
                  │
                  ↓
┌─────────────────────────────────────────┐
│      Action Mapping (Optional)          │
│      - Emotion-to-Action Rules          │
│      - Pattern Detection                │
└─────────────────┬───────────────────────┘
                  │
                  ↓
┌─────────────────────────────────────────┐
│      UI Update (OpenCV Display)         │
│      - Face Bounding Box                │
│      - Emotion Labels                   │
│      - Statistics Display               │
└─────────────────────────────────────────┘
```

## Technology Stack

### Core Technologies
- **Python 3.8+**: Programming language
- **OpenCV**: Computer vision library for face detection
- **DeepFace**: Deep learning library for emotion recognition
- **NumPy**: Numerical computations

### Dependencies
- `opencv-python`: Computer vision
- `deepface`: Emotion recognition
- `numpy`: Numerical operations
- `pillow`: Image processing
- `matplotlib`: Visualization (for future use)
- `pandas`: Data handling (for future use)

## Key Features

### 1. Real-Time Emotion Detection
- Processes video frames in real-time
- Detects 7 emotion classes
- Provides confidence scores

### 2. Face Detection
- Uses Haar Cascade classifier
- Handles multiple faces (processes largest)
- Robust to lighting conditions

### 3. Emotion Analysis
- Uses deep learning models
- Supports 7 emotions: happy, sad, angry, surprise, fear, neutral, disgust
- Provides confidence scores for each emotion

### 4. History and Statistics
- Tracks emotion history
- Calculates average emotions
- Provides trend analysis

### 5. Visual Feedback
- Real-time display of emotions
- Confidence bars
- Statistics visualization
- Face bounding boxes

## Usage Flow

1. **Installation**: Install dependencies from `requirements.txt`
2. **Run Demo**: Execute `python demo.py`
3. **Camera Access**: Grant camera permissions
4. **Face Detection**: Position face in front of camera
5. **Emotion Detection**: System detects and displays emotions
6. **Statistics**: View emotion statistics in real-time
7. **Controls**: Use keyboard controls (q to quit, r to reset)

## Extension Points

### Adding New Emotions
1. Update `EMOTIONS` list in `emotion_detector.py`
2. Add mapping rules in `action_mapper.py`
3. Update documentation

### Adding New Actions
1. Implement action handler in `action_mapper.py`
2. Add mapping rules for emotions
3. Update UI to reflect actions

### Integrating with UI Framework
1. Replace OpenCV display with framework-specific UI
2. Use `EmotionDetector` class as-is
3. Implement action execution in framework

### Custom Models
1. Train custom emotion recognition model
2. Replace DeepFace with custom model
3. Update emotion detection logic

## Testing

### Manual Testing
- Test with different lighting conditions
- Test with different facial expressions
- Test error handling (no face, poor lighting)
- Test performance under load

### Automated Testing (Future)
- Unit tests for emotion detection
- Integration tests for full pipeline
- Performance benchmarks
- Accuracy validation

## Performance Considerations

### Optimization
- Face detection: ~50ms per frame
- Emotion analysis: ~100ms per frame
- UI update: ~20ms per frame
- Total: ~170ms per frame (~6 FPS)

### Improvements (Future)
- Use GPU acceleration
- Optimize face detection (use faster models)
- Cache detection results
- Reduce frame processing rate

## Security and Privacy

### Privacy Features
- Local processing only
- No data transmission
- No permanent storage
- User control over camera

### Security Considerations
- Secure camera access
- Validate input data
- Handle errors gracefully
- Protect against malicious input

## Future Enhancements

1. **Multi-face Detection**: Process multiple faces simultaneously
2. **Voice Emotion**: Add voice-based emotion detection
3. **Text Sentiment**: Analyze text for emotion
4. **UI Integration**: Integrate with real UI frameworks
5. **Personalization**: Learn user-specific patterns
6. **Analytics**: Detailed emotion analytics dashboard
7. **Export Data**: Export emotion data for analysis
8. **Custom Models**: Support for custom emotion models

