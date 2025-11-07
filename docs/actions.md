# Actions

## Emotion-Triggered Actions

This document defines the actions that can be taken based on detected emotional states in emotion-aware interfaces.

## Action Categories

### 1. Interface Adaptation Actions

#### 1.1 Visual Adaptation
**Trigger Emotions**: Any emotion
**Actions**:
- Change color scheme based on emotion
  - Happy: Bright, warm colors
  - Sad: Softer, cooler colors
  - Angry: Calming colors (blues, greens)
  - Fear: Reassuring colors (warm neutrals)
- Adjust brightness and contrast
- Modify animation speed and style
- Change font sizes for readability

**Example**: 
```python
if dominant_emotion == 'happy':
    ui.set_color_scheme('bright_warm')
elif dominant_emotion == 'sad':
    ui.set_color_scheme('soft_cool')
```

#### 1.2 Layout Adaptation
**Trigger Emotions**: Frustration (angry), Confusion (surprise)
**Actions**:
- Simplify interface layout
- Hide non-essential elements
- Increase spacing between elements
- Highlight important actions

**Example**:
```python
if dominant_emotion == 'angry' and confidence > 70:
    ui.simplify_layout()
    ui.show_help_button()
```

#### 1.3 Content Adaptation
**Trigger Emotions**: Sad, Fear, Angry
**Actions**:
- Suggest uplifting content
- Offer help and support resources
- Provide encouragement messages
- Show success stories or positive examples

**Example**:
```python
if dominant_emotion == 'sad':
    ui.show_encouragement_message()
    ui.suggest_positive_content()
```

### 2. Interaction Support Actions

#### 2.1 Navigation Assistance
**Trigger Emotions**: Confusion (surprise), Frustration (angry)
**Actions**:
- Show breadcrumbs more prominently
- Highlight current location
- Suggest next steps
- Provide guided tours

**Example**:
```python
if dominant_emotion == 'surprise' and confidence > 60:
    ui.enhance_navigation_guidance()
    ui.show_contextual_help()
```

#### 2.2 Input Assistance
**Trigger Emotions**: Frustration (angry), Confusion
**Actions**:
- Provide auto-complete suggestions
- Show input validation hints
- Offer template examples
- Simplify form fields

**Example**:
```python
if emotion_history_shows_frustration():
    ui.enhance_input_assistance()
    ui.show_examples()
```

#### 2.3 Error Recovery
**Trigger Emotions**: Frustration (angry), Fear
**Actions**:
- Provide clear error explanations
- Suggest solutions immediately
- Offer undo/redo options
- Prevent destructive actions

**Example**:
```python
if dominant_emotion == 'angry' and error_detected:
    ui.show_detailed_error_explanation()
    ui.suggest_solutions()
    ui.enable_safe_mode()
```

### 3. Communication Actions

#### 3.1 Messaging Tone
**Trigger Emotions**: Sad, Angry, Fear
**Actions**:
- Adjust message tone (more empathetic)
- Use supportive language
- Provide reassurance
- Offer alternatives

**Example**:
```python
if dominant_emotion == 'sad':
    message_tone = 'supportive'
    ui.display_message("We're here to help. Take your time.")
```

#### 3.2 Notification Management
**Trigger Emotions**: Fear, Angry, Sad
**Actions**:
- Reduce notification frequency
- Prioritize important notifications
- Use gentler notification styles
- Delay non-critical notifications

**Example**:
```python
if dominant_emotion in ['fear', 'sad']:
    notification_manager.reduce_frequency()
    notification_manager.use_gentle_style()
```

### 4. Personalization Actions

#### 4.1 Content Recommendation
**Trigger Emotions**: Happy, Sad, Neutral
**Actions**:
- Recommend content matching mood
- Suggest mood-lifting content for negative emotions
- Maintain content preferences based on emotional responses

**Example**:
```python
if dominant_emotion == 'happy':
    recommend_content('energetic', 'engaging')
elif dominant_emotion == 'sad':
    recommend_content('uplifting', 'motivational')
```

#### 4.2 Feature Suggestions
**Trigger Emotions**: Neutral, Surprise
**Actions**:
- Suggest new features when user seems open (neutral)
- Explain features when user seems confused (surprise)
- Hide advanced features when user seems overwhelmed

**Example**:
```python
if dominant_emotion == 'neutral' and engagement_low:
    ui.suggest_new_features()
```

### 5. Wellness Actions

#### 5.1 Break Reminders
**Trigger Emotions**: Angry, Fear, Sad (sustained)
**Actions**:
- Suggest taking a break
- Offer relaxation exercises
- Provide mindfulness prompts
- Recommend physical activity

**Example**:
```python
if sustained_negative_emotion(duration='5min'):
    ui.suggest_break()
    ui.offer_relaxation_exercises()
```

#### 5.2 Progress Celebration
**Trigger Emotions**: Happy, Surprise (positive)
**Actions**:
- Celebrate achievements
- Show progress milestones
- Provide positive reinforcement
- Share success with community

**Example**:
```python
if dominant_emotion == 'happy' and achievement_detected:
    ui.celebrate_achievement()
    ui.show_progress_milestone()
```

## Action Implementation Strategy

### Priority Levels

1. **High Priority**: Safety and error prevention
   - Prevent destructive actions when angry
   - Provide help when frustrated
   - Reassure when fearful

2. **Medium Priority**: User experience enhancement
   - Adapt interface for comfort
   - Provide contextual help
   - Adjust content recommendations

3. **Low Priority**: Nice-to-have features
   - Mood-based content suggestions
   - Aesthetic adaptations
   - Personalization features

### Action Triggers

#### Single Emotion Trigger
```python
if dominant_emotion == 'angry' and confidence > 70:
    execute_action('simplify_interface')
```

#### Emotion History Trigger
```python
if emotion_trend(['sad', 'sad', 'sad'], window='1min'):
    execute_action('suggest_break')
```

#### Confidence-Based Trigger
```python
if dominant_emotion == 'happy' and confidence > 80:
    execute_action('celebrate')
```

#### Duration-Based Trigger
```python
if sustained_emotion('fear', duration='3min'):
    execute_action('provide_reassurance')
```

## Action Execution Framework

### Action Interface
```python
class EmotionAction:
    def __init__(self, name, trigger_emotions, priority):
        self.name = name
        self.trigger_emotions = trigger_emotions
        self.priority = priority
    
    def should_execute(self, emotion_data):
        # Check if action should be triggered
        pass
    
    def execute(self, context):
        # Perform the action
        pass
```

### Action Registry
```python
actions = [
    EmotionAction('simplify_interface', ['angry'], 'high'),
    EmotionAction('suggest_help', ['surprise', 'angry'], 'high'),
    EmotionAction('adjust_colors', ['happy', 'sad'], 'medium'),
    EmotionAction('suggest_break', ['angry', 'sad'], 'medium'),
]
```

## Best Practices

1. **Don't Overwhelm**: Limit actions to avoid overwhelming users
2. **Respect Autonomy**: Actions should be suggestions, not mandates
3. **Transparency**: Inform users why actions are being taken
4. **Reversibility**: All actions should be reversible
5. **Testing**: Test actions with real users to ensure they're helpful
6. **Privacy**: Respect user privacy in action execution
7. **Cultural Sensitivity**: Consider cultural differences in emotional expression

