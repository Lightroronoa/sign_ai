#!/usr/bin/env python3
"""
Test script to verify that all dependencies are installed correctly
"""

def test_imports():
    """Test if all required modules can be imported"""
    try:
        print("Testing imports...")
        
        import cv2
        print("✓ OpenCV imported successfully")
        
        import numpy as np
        print("✓ NumPy imported successfully")
        
        import mediapipe as mp
        print("✓ MediaPipe imported successfully")
        
        print("\nAll dependencies imported successfully!")
        print("You can now run the sign language detector.")
        
        return True
        
    except ImportError as e:
        print(f"✗ Import error: {e}")
        print("\nPlease try installing the alternative requirements:")
        print("pip install -r requirements_alternative.txt")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False

def test_camera():
    """Test if camera is accessible"""
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            print("✓ Camera is accessible")
            cap.release()
            return True
        else:
            print("✗ Camera is not accessible")
            return False
    except Exception as e:
        print(f"✗ Camera test error: {e}")
        return False

if __name__ == "__main__":
    print("Sign Language Detector - Installation Test")
    print("=" * 40)
    
    imports_ok = test_imports()
    camera_ok = test_camera()
    
    if imports_ok and camera_ok:
        print("\n🎉 Everything is working correctly!")
        print("Run: python sign_language_detector.py")
    else:
        print("\n❌ Some issues detected. Please check the errors above.")
