#!/usr/bin/env python3
"""
Demo script to test the sign language detection components
"""

from hand_detector import HandDetector
from alphabet_recognizer import AlphabetRecognizer
from word_former import WordFormer
import cv2

def test_alphabet_recognizer():
    """Test the alphabet recognizer with sample finger patterns"""
    print("Testing Alphabet Recognizer...")
    recognizer = AlphabetRecognizer()
    
    # Test some common patterns
    test_patterns = [
        ([0, 0, 0, 0, 0], "A - Fist"),
        ([0, 1, 1, 1, 1], "B - All fingers up except thumb"),
        ([0, 1, 0, 0, 0], "D - Only index finger up"),
        ([0, 1, 1, 0, 0], "U/V - Index and middle up"),
        ([0, 0, 0, 0, 1], "I/Y - Only pinky up")
    ]
    
    for fingers, description in test_patterns:
        letter = recognizer.recognize_letter(fingers)
        print(f"Pattern {fingers} -> {letter} ({description})")
    
    print()

def test_word_former():
    """Test the word former functionality"""
    print("Testing Word Former...")
    word_former = WordFormer(hold_time=0.1)  # Short hold time for demo
    
    # Simulate adding letters
    test_letters = ['H', 'E', 'L', 'L', 'O']
    
    for letter in test_letters:
        word_former.add_letter(letter)
        print(f"Added '{letter}', current word: '{word_former.get_current_word()}'")
    
    word_former.finish_word()
    print(f"Completed words: {word_former.get_completed_words()}")
    print()

def test_hand_detector():
    """Test hand detector with camera"""
    print("Testing Hand Detector...")
    print("Press 'q' to quit the camera test")
    
    detector = HandDetector()
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open camera")
        return
    
    while True:
        success, img = cap.read()
        if not success:
            break
        
        img = cv2.flip(img, 1)
        img, results = detector.find_hands(img, draw=True)
        
        lm_list = detector.find_position(img, draw=False)
        if len(lm_list) != 0:
            fingers = detector.get_finger_positions(lm_list)
            orientation = detector.get_hand_orientation(lm_list)
            
            cv2.putText(img, f"Fingers: {fingers}", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(img, f"Orientation: {orientation}", (10, 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        cv2.imshow("Hand Detection Test", img)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    print("Hand detector test completed")
    print()

def main():
    """Run all demo tests"""
    print("Sign Language Detection System Demo")
    print("=" * 40)
    print()
    
    # Test alphabet recognizer
    test_alphabet_recognizer()
    
    # Test word former
    test_word_former()
    
    # Test hand detector (requires camera)
    try:
        test_hand_detector()
    except KeyboardInterrupt:
        print("Demo interrupted by user")
    
    print("Demo completed!")

if __name__ == "__main__":
    main()
