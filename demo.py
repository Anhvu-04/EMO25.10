"""
Demo Application for Emotion-Aware Interfaces
Real-time emotion detection from webcam feed
"""

import cv2
import time
import os
import warnings

# Suppress TensorFlow warnings and mutex messages
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
warnings.filterwarnings('ignore')

from emotion_detector import EmotionDetector, draw_emotion_info


def main():
    """Run the emotion detection demo."""
    print("Initializing Emotion Detector...")
    print("This may take a moment on first run (downloading models)...")
    print("(TensorFlow warnings can be ignored)\n")
    
    try:
        detector = EmotionDetector()
        print("✓ Emotion detector initialized successfully!\n")
    except Exception as e:
        print(f"✗ Error initializing emotion detector: {e}")
        print("Please ensure all dependencies are installed correctly.")
        return
    
    # Initialize webcam
    print("Initializing webcam...")
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("✗ Error: Could not open webcam")
        print("Please check that your camera is connected and not being used by another application.")
        return
    
    # Set camera properties for better performance
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    cap.set(cv2.CAP_PROP_FPS, 30)
    
    print("✓ Webcam initialized successfully!\n")
    
    print("="*50)
    print("Emotion-Aware Interface Demo")
    print("="*50)
    print("Press 'q' to quit")
    print("Press 'r' to reset emotion history")
    print("="*50 + "\n")
    print("Starting emotion detection...\n")
    
    fps_time = time.time()
    frame_count = 0
    fps = 0
    
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            # Flip frame horizontally for mirror effect
            frame = cv2.flip(frame, 1)
            
            # Detect emotions (skip every other frame for better performance)
            result = None
            if frame_count % 2 == 0:  # Process every other frame
                result = detector.detect_emotions(frame)
            
            # Get statistics
            stats = detector.get_emotion_statistics()
            
            # Draw information on frame
            if result:
                frame = draw_emotion_info(frame, result, stats)
            else:
                # Show "No face detected" message
                cv2.putText(frame, "Position your face in front of the camera", 
                           (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 
                           0.7, (0, 0, 255), 2)
            
            # Calculate and display FPS
            frame_count += 1
            if time.time() - fps_time >= 1.0:
                fps = frame_count
                frame_count = 0
                fps_time = time.time()
            
            cv2.putText(frame, f"FPS: {fps}", (10, frame.shape[0] - 10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
            
            # Display instructions
            cv2.putText(frame, "Press 'q' to quit, 'r' to reset", 
                       (frame.shape[1] - 300, frame.shape[0] - 10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            # Show frame
            cv2.imshow('Emotion-Aware Interface Demo', frame)
            
            # Handle keyboard input
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('r'):
                detector.reset_history()
                print("Emotion history reset")
            
            # Print dominant emotion to console (every 60 frames to reduce spam)
            if result and frame_count % 60 == 0:
                print(f"Detected: {result['dominant_emotion']} "
                      f"({result['confidence']:.1f}% confidence)")
    
    except KeyboardInterrupt:
        print("\nInterrupted by user")
    
    finally:
        cap.release()
        cv2.destroyAllWindows()
        print("\nDemo ended. Thank you!")
        
        # Print final statistics
        if detector.emotion_history:
            final_stats = detector.get_emotion_statistics()
            print("\nFinal Emotion Statistics:")
            print("-" * 30)
            for emotion, score in sorted(final_stats.items(), 
                                        key=lambda x: x[1], 
                                        reverse=True):
                print(f"{emotion:12s}: {score:6.2f}%")


if __name__ == "__main__":
    main()

