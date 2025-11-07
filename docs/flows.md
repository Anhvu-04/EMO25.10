# Flows

## User Interaction Flows for Emotion-Aware Interfaces

This document describes the interaction flows and user journeys in emotion-aware interfaces.

## Primary Flows

### Flow 1: Initial Detection and Setup

```
User Starts Application
    ↓
Camera Permission Request
    ↓
Camera Activated
    ↓
Face Detection Initialized
    ↓
First Emotion Detection
    ↓
Baseline Emotion Established
    ↓
Interface Adapts to Baseline
    ↓
[Main Interaction Loop]
```

**States**:
- **Initialization**: Loading models, requesting permissions
- **Detection Start**: First successful face detection
- **Baseline**: Establishing user's normal emotional state
- **Adaptation**: Initial interface adaptation

**Actions**:
- Request camera permission
- Initialize emotion detector
- Detect face
- Establish baseline emotions
- Apply initial adaptations

### Flow 2: Real-Time Emotion Detection Loop

```
[Continuous Loop]
    ↓
Capture Frame from Camera
    ↓
Detect Face in Frame
    ↓
    ├─→ No Face Detected → Display "No Face" Message → [Loop]
    ↓
Face Detected
    ↓
Extract Facial Features
    ↓
Analyze Emotions
    ↓
Calculate Confidence Scores
    ↓
Update Emotion History
    ↓
Determine Dominant Emotion
    ↓
Check Emotion Patterns
    ↓
Map Emotion to Actions
    ↓
Execute Interface Actions
    ↓
Update UI Display
    ↓
[Loop Continues]
```

**Key Components**:
- Frame capture (30 FPS target)
- Face detection (Haar Cascade)
- Emotion analysis (DeepFace)
- Action mapping
- UI update

**Performance Targets**:
- Detection latency: <200ms
- Frame rate: ≥10 FPS
- Accuracy: >70% confidence

### Flow 3: Emotion-Triggered Interface Adaptation

```
Dominant Emotion Detected
    ↓
Check Confidence Level
    ↓
    ├─→ Low Confidence (<50%) → Monitor Only → [Continue]
    ↓
Medium/High Confidence (≥50%)
    ↓
Check Emotion Duration
    ↓
    ├─→ Brief (<10s) → Subtle Adaptation → [Continue]
    ↓
Sustained (≥10s)
    ↓
Check Emotion Type
    ↓
    ├─→ Happy → Celebrate, Show Progress
    ├─→ Sad → Encourage, Simplify, Suggest Help
    ├─→ Angry → Simplify, Show Help, Prevent Errors
    ├─→ Surprise → Provide Guidance, Explain
    ├─→ Fear → Reassure, Simplify, Guide
    ├─→ Disgust → Change Content, Offer Alternatives
    └─→ Neutral → Maintain State, Suggest Features
    ↓
Execute Adaptation Actions
    ↓
Update Interface
    ↓
Monitor User Response
    ↓
Adjust Based on Feedback
    ↓
[Continue Detection]
```

**Adaptation Levels**:
1. **Subtle**: Color adjustments, small UI tweaks
2. **Moderate**: Layout changes, additional help
3. **Significant**: Major simplification, prominent help

### Flow 4: Error Handling and Recovery

```
Error Detected (No Face, Detection Failure, etc.)
    ↓
Log Error
    ↓
Check Error Type
    ↓
    ├─→ No Face Detected
    │   ↓
    │   Display "Position Face" Message
    │   ↓
    │   Wait for Face
    │   ↓
    │   [Resume Detection]
    │
    ├─→ Detection Timeout
    │   ↓
    │   Retry Detection
    │   ↓
    │   If Still Failing → Show Error Message
    │   ↓
    │   [Allow Manual Retry]
    │
    └─→ Model Loading Error
        ↓
        Attempt to Download/Reload Model
        ↓
        If Successful → [Resume]
        ↓
        If Failed → Show Error, Provide Instructions
        ↓
        [User Action Required]
```

**Error States**:
- No face detected
- Detection timeout
- Model loading failure
- Camera access denied
- Low confidence detections

### Flow 5: User-Initiated Actions

```
User Presses Key
    ↓
Check Key Pressed
    ↓
    ├─→ 'q' (Quit)
    │   ↓
    │   Stop Detection
    │   ↓
    │   Release Camera
    │   ↓
    │   Display Final Statistics
    │   ↓
    │   Exit Application
    │
    ├─→ 'r' (Reset)
    │   ↓
    │   Clear Emotion History
    │   ↓
    │   Reset Statistics
    │   ↓
    │   Return to Baseline
    │   ↓
    │   [Continue Detection]
    │
    └─→ Other Key
        ↓
        Ignore or Process (Future Feature)
        ↓
        [Continue Detection]
```

**User Controls**:
- Quit application ('q')
- Reset history ('r')
- Future: Pause/resume, adjust sensitivity

### Flow 6: Statistics and Reporting

```
Emotion History Updated
    ↓
Calculate Statistics
    ↓
    ├─→ Average Emotions (Last N frames)
    ├─→ Dominant Emotion Trend
    ├─→ Emotion Transitions
    └─→ Duration Statistics
    ↓
Update Statistics Display
    ↓
[Periodic Update Every N Frames]
```

**Statistics Calculated**:
- Average emotion scores
- Dominant emotion frequency
- Emotion transition patterns
- Duration of each emotion
- Confidence trends

### Flow 7: Multi-Emotion Handling

```
Multiple Faces Detected
    ↓
Select Primary Face (Largest)
    ↓
Analyze Primary Face
    ↓
Store Other Faces (Optional)
    ↓
Continue with Primary Face
    ↓
[Future: Process All Faces]
```

**Current Behavior**:
- Process largest face only
- Ignore other faces

**Future Enhancement**:
- Process all faces
- Show statistics for each
- Group emotion detection

## State Diagram

```
[Initialization]
    ↓
[Camera Setup]
    ↓
[Detection Active]
    ├─→ [Face Detected] → [Emotion Analysis] → [Action Mapping] → [UI Update]
    ├─→ [No Face] → [Wait State]
    └─→ [Error] → [Error Handling] → [Recovery] → [Detection Active]
    ↓
[User Interaction]
    ├─→ [Quit] → [Cleanup] → [Exit]
    └─→ [Reset] → [Clear History] → [Detection Active]
```

## Interaction Scenarios

### Scenario 1: Happy User Flow

```
1. User starts application
2. Face detected, baseline established (neutral)
3. User sees something enjoyable
4. Happy emotion detected (high confidence)
5. Interface celebrates, shows progress
6. User continues, maintains happy state
7. Interface maintains positive adaptations
8. User completes task successfully
9. Final statistics show mostly happy emotions
```

### Scenario 2: Frustrated User Flow

```
1. User starts application
2. Face detected, baseline established
3. User encounters difficulty
4. Angry emotion detected (medium confidence)
5. Interface simplifies layout, shows help
6. User still frustrated (sustained anger)
7. Interface shows prominent help, suggests break
8. User calms down (emotion returns to neutral)
9. Interface gradually returns to normal
10. User successfully completes task
```

### Scenario 3: Confused User Flow

```
1. User starts application
2. Face detected
3. User encounters new feature
4. Surprise emotion detected
5. Interface provides contextual help
6. User reads help, understands
7. Emotion returns to neutral/happy
8. Interface maintains helpful state
9. User successfully uses feature
```

### Scenario 4: Error Recovery Flow

```
1. User is working normally
2. Error occurs (system or user error)
3. Angry/fear emotion detected
4. Interface:
   a. Explains error clearly
   b. Provides solutions
   c. Simplifies interface
   d. Prevents further errors
5. User follows solution
6. Error resolved
7. Emotion returns to neutral
8. Interface returns to normal
9. User continues successfully
```

## Performance Flow Considerations

### Frame Processing Pipeline

```
Frame Capture (33ms)
    ↓
Face Detection (50ms)
    ↓
Emotion Analysis (100ms)
    ↓
Action Mapping (10ms)
    ↓
UI Update (20ms)
    ↓
Total: ~213ms per frame
    ↓
Target: <200ms (5 FPS minimum, 10 FPS target)
```

**Optimization Strategies**:
- Parallel processing where possible
- Skip frames if processing is slow
- Cache detection results
- Optimize UI updates

### Memory Management Flow

```
Detection Cycle
    ↓
Store Emotion Data
    ↓
Check History Size
    ↓
    ├─→ History < Max → [Continue]
    ↓
History ≥ Max
    ↓
Remove Oldest Entries
    ↓
Maintain Max History Size
    ↓
[Continue]
```

## Future Flow Enhancements

### Flow 8: Learning and Personalization

```
User Interactions Over Time
    ↓
Collect Emotion Patterns
    ↓
Learn User Preferences
    ↓
Adapt Mapping Rules
    ↓
Personalize Interface
    ↓
Improve Accuracy
```

### Flow 9: Multi-Modal Emotion Detection

```
Facial Emotion Detection
    ↓
Voice Emotion Detection (Future)
    ↓
Text Sentiment Analysis (Future)
    ↓
Combine Signals
    ↓
Improved Accuracy
    ↓
Better Adaptations
```

### Flow 10: Collaborative Emotion Awareness

```
Multiple Users Detected
    ↓
Individual Emotion Tracking
    ↓
Group Emotion Analysis
    ↓
Adapt Interface for Group
    ↓
Support Collaboration
```

## Flow Best Practices

1. **Smooth Transitions**: Avoid abrupt changes between states
2. **Feedback Loops**: Provide clear feedback at each stage
3. **Error Recovery**: Graceful handling of all error states
4. **Performance**: Maintain real-time performance
5. **User Control**: Always allow user to override or quit
6. **Privacy**: Protect user data throughout flows
7. **Accessibility**: Ensure flows work for all users
8. **Testing**: Test all flows with real users

