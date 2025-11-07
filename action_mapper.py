"""
Action Mapper - Maps detected emotions to interface actions
Example implementation of emotion-to-action mapping
"""

from typing import Dict, List, Optional
from emotion_detector import EmotionDetector


class EmotionActionMapper:
    """Maps emotions to interface actions based on mapping rules."""
    
    def __init__(self):
        self.action_history: List[Dict] = []
    
    def map_emotion_to_actions(self, emotion_data: Dict, 
                               context: Optional[Dict] = None) -> List[str]:
        """
        Map detected emotion to list of actions.
        
        Args:
            emotion_data: Emotion detection result
            context: Optional context information
            
        Returns:
            List of action names to execute
        """
        if not emotion_data:
            return []
        
        dominant_emotion = emotion_data['dominant_emotion']
        confidence = emotion_data.get('confidence', 0)
        
        # Get mapping function for emotion
        mapper = getattr(self, f'map_{dominant_emotion}', self.map_neutral)
        actions = mapper(emotion_data, context or {})
        
        # Filter by confidence
        if confidence < 50:
            # Low confidence - only subtle actions
            actions = [a for a in actions if 'subtle' in a or 'monitor' in a]
        
        return actions
    
    def map_happy(self, emotion_data: Dict, context: Dict) -> List[str]:
        """Map happy emotion to actions."""
        actions = []
        confidence = emotion_data.get('confidence', 0)
        
        if confidence > 80:
            actions.extend([
                'celebrate_achievement',
                'show_progress',
                'suggest_engaging_content'
            ])
        elif confidence > 60:
            actions.extend([
                'maintain_positive_state',
                'show_encouragement'
            ])
        
        return actions
    
    def map_sad(self, emotion_data: Dict, context: Dict) -> List[str]:
        """Map sad emotion to actions."""
        actions = []
        confidence = emotion_data.get('confidence', 0)
        duration = emotion_data.get('duration', 0)
        
        if duration > 30:  # Sustained sadness
            actions.extend([
                'suggest_break',
                'offer_support_resources'
            ])
        
        if confidence > 70:
            actions.extend([
                'simplify_interface',
                'provide_encouragement',
                'suggest_positive_content'
            ])
        
        return actions
    
    def map_angry(self, emotion_data: Dict, context: Dict) -> List[str]:
        """Map angry emotion to actions."""
        actions = []
        confidence = emotion_data.get('confidence', 0)
        duration = emotion_data.get('duration', 0)
        
        # Immediate actions for high confidence or sustained anger
        if confidence > 65 or duration > 15:
            actions.extend([
                'simplify_interface_immediately',
                'show_help_prominently',
                'prevent_destructive_actions'
            ])
        
        if duration > 30:
            actions.extend([
                'suggest_break',
                'offer_alternatives'
            ])
        
        return actions
    
    def map_surprise(self, emotion_data: Dict, context: Dict) -> List[str]:
        """Map surprise emotion to actions."""
        actions = []
        confidence = emotion_data.get('confidence', 0)
        
        if confidence > 50:
            actions.extend([
                'provide_contextual_help',
                'highlight_current_state',
                'guide_navigation'
            ])
        
        return actions
    
    def map_fear(self, emotion_data: Dict, context: Dict) -> List[str]:
        """Map fear emotion to actions."""
        actions = []
        confidence = emotion_data.get('confidence', 0)
        duration = emotion_data.get('duration', 0)
        
        if confidence > 55 or duration > 20:
            actions.extend([
                'provide_reassurance',
                'simplify_choices',
                'show_safety_indicators',
                'reduce_notifications'
            ])
        
        return actions
    
    def map_disgust(self, emotion_data: Dict, context: Dict) -> List[str]:
        """Map disgust emotion to actions."""
        actions = []
        confidence = emotion_data.get('confidence', 0)
        
        if confidence > 50:
            actions.extend([
                'change_content',
                'offer_alternatives',
                'adjust_visual_style'
            ])
        
        return actions
    
    def map_neutral(self, emotion_data: Dict, context: Dict) -> List[str]:
        """Map neutral emotion to actions."""
        actions = ['maintain_current_state']
        
        if context.get('engagement_low', False):
            actions.append('suggest_features')
        
        return actions
    
    def detect_emotion_pattern(self, emotion_history: List[str]) -> List[str]:
        """
        Detect patterns in emotion history and return actions.
        
        Args:
            emotion_history: List of recent dominant emotions
            
        Returns:
            List of actions based on patterns
        """
        if len(emotion_history) < 3:
            return []
        
        recent = emotion_history[-3:]
        
        # Pattern: Repeated negative emotions
        if recent == ['angry', 'angry', 'angry']:
            return ['urgent_help', 'simplify_interface', 'suggest_break']
        
        if recent == ['sad', 'sad', 'sad']:
            return ['offer_support', 'suggest_positive_content']
        
        # Pattern: Improvement (negative to positive)
        if recent[-2] in ['sad', 'angry'] and recent[-1] == 'happy':
            return ['celebrate_improvement', 'show_achievement']
        
        return []


class ActionExecutor:
    """Executes actions based on emotion mappings."""
    
    def __init__(self):
        self.action_handlers = {
            'celebrate_achievement': self.celebrate_achievement,
            'simplify_interface': self.simplify_interface,
            'show_help': self.show_help,
            'suggest_break': self.suggest_break,
            # Add more handlers as needed
        }
    
    def execute_actions(self, actions: List[str], context: Dict = None):
        """
        Execute a list of actions.
        
        Args:
            actions: List of action names
            context: Optional context for actions
        """
        for action in actions:
            handler = self.action_handlers.get(action)
            if handler:
                handler(context or {})
            else:
                print(f"Action '{action}' not implemented")
    
    def celebrate_achievement(self, context: Dict):
        """Celebrate user achievement."""
        print("🎉 Celebrating achievement!")
        # In real implementation: show celebration animation, play sound, etc.
    
    def simplify_interface(self, context: Dict):
        """Simplify the interface."""
        print("🔧 Simplifying interface...")
        # In real implementation: hide non-essential elements, increase spacing, etc.
    
    def show_help(self, context: Dict):
        """Show help prominently."""
        print("❓ Showing help...")
        # In real implementation: show help panel, highlight help button, etc.
    
    def suggest_break(self, context: Dict):
        """Suggest taking a break."""
        print("☕ Suggesting break...")
        # In real implementation: show break suggestion modal, offer timer, etc.


# Example usage
if __name__ == "__main__":
    # Create mapper and executor
    mapper = EmotionActionMapper()
    executor = ActionExecutor()
    
    # Example emotion data
    emotion_data = {
        'dominant_emotion': 'angry',
        'confidence': 75,
        'duration': 20
    }
    
    # Map emotion to actions
    actions = mapper.map_emotion_to_actions(emotion_data)
    print(f"Detected emotion: {emotion_data['dominant_emotion']}")
    print(f"Actions to execute: {actions}")
    
    # Execute actions
    executor.execute_actions(actions)

