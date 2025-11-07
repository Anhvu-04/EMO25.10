"""
Emotion Detection Module using Facial Recognition
Detects emotions from facial expressions using deep learning models
"""

import cv2
import numpy as np
import os
import warnings

# Suppress TensorFlow warnings
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
warnings.filterwarnings('ignore')

from deepface import DeepFace
from typing import Dict, List, Tuple, Optional, Any
import time


class EmotionDetector:
    """Detects emotions from facial images using deep learning."""
    
    # Supported emotions
    EMOTIONS = ['angry', 'disgust', 'fear', 'happy', 'sad', 'surprise', 'neutral']
    
    def __init__(self, model_name: str = 'Emotion', backend: str = 'opencv'):
        """
        Initialize the emotion detector.
        
        Args:
            model_name: Model to use ('Emotion', 'VGG-Face', etc.)
            backend: Backend to use ('opencv', 'ssd', 'mtcnn', etc.)
        """
        self.model_name = model_name
        self.backend = backend
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        self.emotion_history: List[Dict[str, float]] = []
        self.max_history = 100
        
    def detect_emotions(self, frame: np.ndarray) -> Optional[Dict[str, Any]]:
        """
        Detect emotions from a frame.
        
        Args:
            frame: BGR image frame from camera
            
        Returns:
            Dictionary with emotion predictions and face location, or None
        """
        try:
            # Convert BGR to RGB for DeepFace
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # Detect face first using OpenCV for faster processing
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = self.face_cascade.detectMultiScale(
                gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30)
            )
            
            if len(faces) == 0:
                return None
            
            # Use the largest face
            x, y, w, h = max(faces, key=lambda f: f[2] * f[3])
            face_roi = rgb_frame[y:y+h, x:x+w]
            
            # Analyze emotions using DeepFace
            # Use opencv backend for faster processing
            result = DeepFace.analyze(
                face_roi,
                actions=['emotion'],
                enforce_detection=False,
                silent=True,
                detector_backend='opencv'  # Use OpenCV for faster face detection
            )
            
            # Extract emotion predictions
            emotions = result[0]['emotion'] if isinstance(result, list) else result['emotion']
            
            # Store in history
            self.emotion_history.append(emotions)
            if len(self.emotion_history) > self.max_history:
                self.emotion_history.pop(0)
            
            return {
                'emotions': emotions,
                'dominant_emotion': result[0]['dominant_emotion'] if isinstance(result, list) else result['dominant_emotion'],
                'face_box': (x, y, w, h),
                'confidence': max(emotions.values())
            }
            
        except Exception as e:
            # Silently handle errors to avoid console spam
            # Common errors: face too small, model loading, etc.
            # Uncomment the line below for debugging
            # print(f"Error in emotion detection: {e}")
            return None
    
    def get_dominant_emotion(self, frame: np.ndarray) -> Optional[str]:
        """
        Get the dominant emotion from a frame.
        
        Args:
            frame: BGR image frame
            
        Returns:
            Dominant emotion string or None
        """
        result = self.detect_emotions(frame)
        return result['dominant_emotion'] if result else None
    
    def get_emotion_statistics(self) -> Dict[str, float]:
        """
        Get statistics of detected emotions over history.
        
        Returns:
            Dictionary with average emotion scores
        """
        if not self.emotion_history:
            return {emotion: 0.0 for emotion in self.EMOTIONS}
        
        avg_emotions = {emotion: 0.0 for emotion in self.EMOTIONS}
        for emotion_data in self.emotion_history:
            for emotion, score in emotion_data.items():
                if emotion in avg_emotions:
                    avg_emotions[emotion] += score
        
        # Normalize
        count = len(self.emotion_history)
        for emotion in avg_emotions:
            avg_emotions[emotion] /= count
        
        return avg_emotions
    
    def reset_history(self):
        """Reset emotion detection history."""
        self.emotion_history = []


def draw_emotion_info(frame: np.ndarray, result: Dict[str, Any], 
                     stats: Optional[Dict[str, float]] = None) -> np.ndarray:
    """
    Draw emotion information on frame.
    
    Args:
        frame: BGR image frame
        result: Emotion detection result
        stats: Optional emotion statistics
        
    Returns:
        Frame with drawn information
    """
    if not result:
        return frame
    
    # Draw face bounding box
    x, y, w, h = result['face_box']
    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
    
    # Draw dominant emotion
    dominant = result['dominant_emotion']
    confidence = result['confidence']
    cv2.putText(frame, f"{dominant}: {confidence:.1f}%", 
                (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 
                0.7, (0, 255, 0), 2)
    
    # Draw emotion bars
    emotions = result['emotions']
    bar_width = 200
    bar_height = 15
    start_y = 30
    
    for i, (emotion, score) in enumerate(sorted(emotions.items(), 
                                                key=lambda x: x[1], 
                                                reverse=True)[:5]):
        y_pos = start_y + i * (bar_height + 5)
        
        # Emotion label
        cv2.putText(frame, f"{emotion}:", (10, y_pos + 12), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Background bar
        cv2.rectangle(frame, (100, y_pos), 
                     (100 + bar_width, y_pos + bar_height), 
                     (50, 50, 50), -1)
        
        # Emotion score bar
        bar_length = int((score / 100) * bar_width)
        color = (0, 255, 0) if emotion == dominant else (100, 100, 255)
        cv2.rectangle(frame, (100, y_pos), 
                     (100 + bar_length, y_pos + bar_height), 
                     color, -1)
        
        # Score text
        cv2.putText(frame, f"{score:.1f}%", 
                   (310, y_pos + 12), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    # Draw statistics if provided
    if stats:
        stats_text = "Avg Emotions (last 100 frames):"
        cv2.putText(frame, stats_text, (10, frame.shape[0] - 80), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)
        
        top_stats = sorted(stats.items(), key=lambda x: x[1], reverse=True)[:3]
        for i, (emotion, score) in enumerate(top_stats):
            y_pos = frame.shape[0] - 60 + i * 15
            cv2.putText(frame, f"{emotion}: {score:.1f}%", 
                       (10, y_pos), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)
    
    return frame

