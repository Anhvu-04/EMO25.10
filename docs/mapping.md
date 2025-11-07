# Mapping

## Emotion-to-Action Mapping Strategies

This document defines how detected emotions map to specific interface actions and adaptations.

## Emotion Characteristics

### Happy 😊
- **Characteristics**: Positive, engaged, satisfied
- **Confidence Range**: Usually high (60-95%)
- **Duration Patterns**: Can be brief or sustained
- **Context**: Success, achievement, enjoyment

### Sad 😢
- **Characteristics**: Low energy, disengaged, disappointed
- **Confidence Range**: Moderate to high (50-85%)
- **Duration Patterns**: Often sustained
- **Context**: Frustration, loss, difficulty

### Angry 😠
- **Characteristics**: High arousal, frustrated, tense
- **Confidence Range**: Moderate to high (55-90%)
- **Duration Patterns**: Can be brief spikes or sustained
- **Context**: Errors, obstacles, confusion

### Surprise 😲
- **Characteristics**: Alert, confused, uncertain
- **Confidence Range**: Variable (40-80%)
- **Duration Patterns**: Usually brief
- **Context**: Unexpected events, new features, errors

### Fear 😨
- **Characteristics**: Anxious, worried, uncertain
- **Confidence Range**: Moderate (45-75%)
- **Duration Patterns**: Can be sustained
- **Context**: Uncertainty, complexity, errors

### Disgust 😖
- **Characteristics**: Negative, rejecting, averse
- **Confidence Range**: Lower (30-65%)
- **Duration Patterns**: Usually brief
- **Context**: Unpleasant content, poor design

### Neutral 😐
- **Characteristics**: Balanced, calm, focused
- **Confidence Range**: Variable (40-90%)
- **Duration Patterns**: Often sustained
- **Context**: Normal operation, concentration

## Primary Mapping Table

| Emotion | Primary Actions | Secondary Actions | Conditions |
|---------|----------------|-------------------|------------|
| **Happy** | - Celebrate achievements<br>- Show progress<br>- Suggest engaging content | - Maintain current state<br>- Offer advanced features | Confidence > 60% |
| **Sad** | - Provide encouragement<br>- Simplify interface<br>- Suggest positive content | - Offer help resources<br>- Reduce complexity | Sustained > 30s OR Confidence > 70% |
| **Angry** | - Simplify interface immediately<br>- Show help prominently<br>- Prevent destructive actions | - Suggest break<br>- Offer alternatives | Confidence > 65% OR Sustained > 15s |
| **Surprise** | - Provide contextual help<br>- Explain current state<br>- Guide navigation | - Highlight important elements<br>- Show tooltips | Confidence > 50% |
| **Fear** | - Provide reassurance<br>- Simplify choices<br>- Show safety indicators | - Reduce notifications<br>- Offer step-by-step guidance | Confidence > 55% OR Sustained > 20s |
| **Disgust** | - Change content<br>- Offer alternatives<br>- Adjust visual style | - Simplify presentation<br>- Provide preferences | Confidence > 50% |
| **Neutral** | - Maintain current state<br>- Show subtle enhancements | - Suggest features<br>- Provide information | No special conditions |

## Detailed Mapping Rules

### 1. Happy Emotion Mapping

```python
def map_happy_emotion(emotion_data, context):
    actions = []
    
    if emotion_data['confidence'] > 80:
        # High confidence happy
        if context.has_achievement():
            actions.append('celebrate_achievement')
            actions.append('show_progress')
        
        if context.engagement_low():
            actions.append('suggest_new_features')
            actions.append('show_advanced_options')
    
    elif emotion_data['confidence'] > 60:
        # Moderate confidence happy
        actions.append('maintain_positive_state')
        actions.append('suggest_engaging_content')
    
    return actions
```

**UI Changes**:
- Bright, warm color palette
- Smooth, energetic animations
- Celebration effects (confetti, etc.)
- Progress indicators

### 2. Sad Emotion Mapping

```python
def map_sad_emotion(emotion_data, context):
    actions = []
    
    if emotion_data['duration'] > 30:  # Sustained sadness
        actions.append('suggest_break')
        actions.append('offer_support_resources')
    
    if emotion_data['confidence'] > 70:
        actions.append('simplify_interface')
        actions.append('provide_encouragement')
        actions.append('suggest_positive_content')
    
    if context.has_errors():
        actions.append('show_solutions')
        actions.append('provide_help')
    
    return actions
```

**UI Changes**:
- Softer, cooler colors
- Reduced animation intensity
- Encouragement messages
- Simplified navigation

### 3. Angry Emotion Mapping

```python
def map_angry_emotion(emotion_data, context):
    actions = []
    
    # Immediate actions for high confidence or sustained anger
    if emotion_data['confidence'] > 65 or emotion_data['duration'] > 15:
        actions.append('simplify_interface_immediately')
        actions.append('show_help_prominently')
        actions.append('prevent_destructive_actions')
        actions.append('enable_safe_mode')
    
    if emotion_data['duration'] > 30:
        actions.append('suggest_break')
        actions.append('offer_alternatives')
    
    if context.has_errors():
        actions.append('explain_errors_clearly')
        actions.append('provide_solutions')
    
    return actions
```

**UI Changes**:
- Calming color scheme (blues, greens)
- Minimal distractions
- Large, clear help button
- Simplified layout
- Disabled destructive actions

### 4. Surprise Emotion Mapping

```python
def map_surprise_emotion(emotion_data, context):
    actions = []
    
    if emotion_data['confidence'] > 50:
        # User seems confused or surprised
        if context.is_new_feature():
            actions.append('explain_feature')
            actions.append('show_tutorial')
        else:
            actions.append('provide_contextual_help')
            actions.append('highlight_current_state')
            actions.append('guide_navigation')
    
    return actions
```

**UI Changes**:
- Highlight relevant elements
- Show tooltips and explanations
- Enhanced navigation guidance
- Contextual help panels

### 5. Fear Emotion Mapping

```python
def map_fear_emotion(emotion_data, context):
    actions = []
    
    if emotion_data['confidence'] > 55 or emotion_data['duration'] > 20:
        actions.append('provide_reassurance')
        actions.append('simplify_choices')
        actions.append('show_safety_indicators')
        actions.append('reduce_notifications')
    
    if context.has_complex_task():
        actions.append('offer_step_by_step_guidance')
        actions.append('break_down_task')
    
    return actions
```

**UI Changes**:
- Warm, reassuring colors
- Clear safety indicators
- Step-by-step guides
- Reduced visual complexity
- Reassurance messages

### 6. Disgust Emotion Mapping

```python
def map_disgust_emotion(emotion_data, context):
    actions = []
    
    if emotion_data['confidence'] > 50:
        actions.append('change_content')
        actions.append('offer_alternatives')
        actions.append('adjust_visual_style')
        actions.append('provide_preferences')
    
    return actions
```

**UI Changes**:
- Alternative content options
- Style customization options
- Preference settings
- Content filtering

### 7. Neutral Emotion Mapping

```python
def map_neutral_emotion(emotion_data, context):
    actions = []
    
    # Neutral is usually good - maintain state
    if context.engagement_low():
        actions.append('suggest_features')
        actions.append('provide_information')
    else:
        actions.append('maintain_current_state')
        actions.append('show_subtle_enhancements')
    
    return actions
```

**UI Changes**:
- Balanced, professional appearance
- Subtle enhancements
- Optional feature suggestions
- Information panels

## Composite Mapping Strategies

### Emotion Transitions
```python
def map_emotion_transition(previous_emotion, current_emotion):
    transitions = {
        ('sad', 'happy'): ['celebrate_improvement', 'show_achievement'],
        ('angry', 'neutral'): ['acknowledge_resolution', 'offer_feedback'],
        ('fear', 'happy'): ['provide_reassurance', 'celebrate_courage'],
        ('surprise', 'happy'): ['explain_success', 'show_progress'],
    }
    return transitions.get((previous_emotion, current_emotion), [])
```

### Emotion Patterns
```python
def map_emotion_pattern(emotion_history):
    # Detect patterns in emotion history
    if pattern_detected(emotion_history, ['angry', 'angry', 'angry']):
        return ['urgent_help', 'simplify_interface', 'suggest_break']
    
    if pattern_detected(emotion_history, ['sad', 'sad', 'sad']):
        return ['offer_support', 'suggest_positive_content', 'provide_encouragement']
    
    if pattern_detected(emotion_history, ['happy', 'happy', 'happy']):
        return ['maintain_positive_state', 'offer_advanced_features']
    
    return []
```

## Confidence-Based Mapping

### High Confidence (≥75%)
- Take immediate, strong actions
- Make significant interface changes
- Provide prominent feedback

### Medium Confidence (50-74%)
- Take moderate actions
- Make subtle interface changes
- Provide moderate feedback

### Low Confidence (<50%)
- Take minimal or no actions
- Maintain current state
- Monitor for pattern changes

## Duration-Based Mapping

### Brief (<10 seconds)
- Quick, temporary adaptations
- Subtle changes
- Monitor for continuation

### Sustained (10-60 seconds)
- More significant adaptations
- Persistent changes
- Consider pattern recognition

### Extended (>60 seconds)
- Strong, persistent adaptations
- Major interface changes
- Consider intervention suggestions

## Context-Aware Mapping

### Task Context
- **Error State**: Prioritize help and solutions
- **Success State**: Celebrate and show progress
- **Learning State**: Provide guidance and explanations
- **Creative State**: Maintain flow, reduce interruptions

### User Context
- **New User**: More guidance and explanations
- **Experienced User**: Subtle adaptations
- **Returning User**: Personalized based on history

## Implementation Example

```python
class EmotionActionMapper:
    def __init__(self):
        self.mapping_rules = {
            'happy': self.map_happy,
            'sad': self.map_sad,
            'angry': self.map_angry,
            'surprise': self.map_surprise,
            'fear': self.map_fear,
            'disgust': self.map_disgust,
            'neutral': self.map_neutral,
        }
    
    def map_emotion_to_actions(self, emotion_data, context):
        emotion = emotion_data['dominant_emotion']
        mapper = self.mapping_rules.get(emotion, self.map_neutral)
        return mapper(emotion_data, context)
    
    def map_happy(self, emotion_data, context):
        # Implementation as shown above
        pass
    
    # ... other mappers
```

## Best Practices

1. **Gradual Transitions**: Avoid abrupt changes
2. **User Control**: Always allow users to override
3. **Testing**: Test mappings with real users
4. **Privacy**: Respect user privacy in mapping decisions
5. **Accessibility**: Ensure mappings don't interfere with accessibility
6. **Cultural Sensitivity**: Consider cultural differences
7. **Feedback Loops**: Learn from user responses to mappings

