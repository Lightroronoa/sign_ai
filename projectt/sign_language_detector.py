import cv2
import numpy as np
import time
from hand_detector import HandDetector
from alphabet_recognizer import AlphabetRecognizer
from word_former import WordFormer

class SignLanguageDetector:
    def __init__(self):
        """
        Initialize the sign language detector application
        """
        self.hand_detector = HandDetector()
        self.alphabet_recognizer = AlphabetRecognizer()
        self.word_former = WordFormer()
        
        # UI settings
        self.window_width = 1280
        self.window_height = 720
        self.panel_width = 400
        
        # Colors (BGR format)
        self.colors = {
            'white': (255, 255, 255),
            'black': (0, 0, 0),
            'blue': (255, 0, 0),
            'green': (0, 255, 0),
            'red': (0, 0, 255),
            'yellow': (0, 255, 255),
            'purple': (255, 0, 255),
            'orange': (0, 165, 255)
        }
        
        # Control variables
        self.is_recording = False
        self.show_instructions = True
        
    def create_ui_panel(self, img):
        """
        Create the UI panel on the right side of the image
        
        Args:
            img: Input image
            
        Returns:
            img: Image with UI panel added
        """
        # Create a black panel
        panel = np.zeros((self.window_height, self.panel_width, 3), dtype=np.uint8)
        
        # Title
        cv2.putText(panel, "Sign Language", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, self.colors['white'], 2)
        cv2.putText(panel, "Detector", (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 1, self.colors['white'], 2)
        
        # Current letter
        current_letter = self.word_former.current_letter if self.word_former.current_letter else "None"
        cv2.putText(panel, f"Current Letter: {current_letter}", (20, 140), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, self.colors['yellow'], 2)
        
        # Current word
        current_word = self.word_former.get_current_word()
        cv2.putText(panel, f"Current Word:", (20, 180), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, self.colors['white'], 2)
        
        # Word text (with word wrapping)
        word_text = current_word if current_word else "None"
        if len(word_text) > 20:
            word_text = word_text[:17] + "..."
        cv2.putText(panel, word_text, (20, 210), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, self.colors['green'], 2)
        
        # Completed words
        cv2.putText(panel, "Completed Words:", (20, 260), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, self.colors['white'], 2)
        
        completed_words = self.word_former.get_completed_words()
        if completed_words:
            # Show last 3 completed words
            recent_words = completed_words[-3:]
            for i, word in enumerate(recent_words):
                y_pos = 290 + (i * 30)
                cv2.putText(panel, f"• {word}", (20, y_pos), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, self.colors['blue'], 1)
        else:
            cv2.putText(panel, "None", (20, 290), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, self.colors['red'], 1)
        
        # Full text
        cv2.putText(panel, "Full Text:", (20, 400), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, self.colors['white'], 2)
        
        full_text = self.word_former.get_full_text()
        if full_text:
            # Word wrap for long text
            words = full_text.split()
            lines = []
            current_line = ""
            
            for word in words:
                if len(current_line + word) < 25:
                    current_line += word + " "
                else:
                    lines.append(current_line.strip())
                    current_line = word + " "
            
            if current_line:
                lines.append(current_line.strip())
            
            # Show last 4 lines
            display_lines = lines[-4:]
            for i, line in enumerate(display_lines):
                y_pos = 430 + (i * 25)
                cv2.putText(panel, line, (20, y_pos), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.4, self.colors['purple'], 1)
        else:
            cv2.putText(panel, "No text yet", (20, 430), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, self.colors['red'], 1)
        
        # Instructions
        if self.show_instructions:
            cv2.putText(panel, "Instructions:", (20, 550), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, self.colors['white'], 2)
            cv2.putText(panel, "• Hold letter for 2s to add", (20, 580), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, self.colors['white'], 1)
            cv2.putText(panel, "• Press 'SPACE' for space", (20, 600), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, self.colors['white'], 1)
            cv2.putText(panel, "• Press 'ENTER' to finish word", (20, 620), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, self.colors['white'], 1)
            cv2.putText(panel, "• Press 'C' to clear word", (20, 640), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, self.colors['white'], 1)
            cv2.putText(panel, "• Press 'R' to reset all", (20, 660), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, self.colors['white'], 1)
            cv2.putText(panel, "• Press 'I' to toggle instructions", (20, 680), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, self.colors['white'], 1)
        
        # Resize both images to match heights
        img_height = img.shape[0]
        panel_height = panel.shape[0]
        
        # Use the smaller height to avoid cropping
        target_height = min(img_height, panel_height)
        
        # Resize images to match target height
        if img_height != target_height:
            img_width = int(img.shape[1] * target_height / img_height)
            img = cv2.resize(img, (img_width, target_height))
        
        if panel_height != target_height:
            panel_width = int(panel.shape[1] * target_height / panel_height)
            panel = cv2.resize(panel, (panel_width, target_height))
        
        # Combine main image with panel
        combined = np.hstack((img, panel))
        
        return combined
    
    def draw_hand_info(self, img, lm_list, fingers, letter, hand_orientation):
        """
        Draw hand information on the image
        
        Args:
            img: Input image
            lm_list: List of hand landmarks
            fingers: List of finger states
            letter: Recognized letter
            hand_orientation: Hand orientation
            
        Returns:
            img: Image with hand information drawn
        """
        if len(lm_list) != 0:
            # Draw hand orientation
            cv2.putText(img, f"Hand: {hand_orientation}", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, self.colors['white'], 2)
            
            # Draw finger states
            finger_names = ['Thumb', 'Index', 'Middle', 'Ring', 'Pinky']
            for i, (name, state) in enumerate(zip(finger_names, fingers)):
                color = self.colors['green'] if state else self.colors['red']
                cv2.putText(img, f"{name}: {'Up' if state else 'Down'}", (10, 60 + i * 25), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
            
            # Draw recognized letter
            cv2.putText(img, f"Letter: {letter}", (10, 200), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, self.colors['yellow'], 2)
            
            # Draw letter description
            description = self.alphabet_recognizer.get_letter_description(letter)
            # Split long descriptions into multiple lines
            words = description.split()
            lines = []
            current_line = ""
            
            for word in words:
                if len(current_line + word) < 30:
                    current_line += word + " "
                else:
                    lines.append(current_line.strip())
                    current_line = word + " "
            
            if current_line:
                lines.append(current_line.strip())
            
            for i, line in enumerate(lines[:3]):  # Show max 3 lines
                cv2.putText(img, line, (10, 240 + i * 20), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.4, self.colors['white'], 1)
        
        return img
    
    def run(self):
        """
        Run the main application loop
        """
        # Try different camera indices
        cap = None
        for camera_index in [0, 1, 2]:
            print(f"Trying camera index {camera_index}...")
            cap = cv2.VideoCapture(camera_index)
            if cap.isOpened():
                # Test if we can actually read from the camera
                ret, frame = cap.read()
                if ret and frame is not None:
                    print(f"Successfully opened camera {camera_index}")
                    break
                else:
                    cap.release()
                    cap = None
            else:
                cap.release()
                cap = None
        
        if cap is None or not cap.isOpened():
            print("Error: Could not open any camera")
            print("Please check:")
            print("1. Camera is connected and not being used by another application")
            print("2. Camera permissions are granted")
            print("3. Try closing other applications that might be using the camera")
            return
        
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.window_width - self.panel_width)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.window_height)
        
        print("Sign Language Detector Started!")
        print("Press 'q' to quit")
        
        while True:
            success, img = cap.read()
            if not success:
                print("Warning: Could not read from camera, retrying...")
                # Try to reinitialize camera
                cap.release()
                cap = cv2.VideoCapture(0)
                if not cap.isOpened():
                    print("Error: Camera connection lost")
                    break
                continue
            
            # Flip image horizontally for mirror effect
            img = cv2.flip(img, 1)
            
            # Find hands
            img, results = self.hand_detector.find_hands(img, draw=True)
            
            # Get hand landmarks and recognize letter
            lm_list = self.hand_detector.find_position(img, draw=False)
            
            if len(lm_list) != 0:
                # Get finger positions
                fingers = self.hand_detector.get_finger_positions(lm_list)
                
                # Get hand orientation
                hand_orientation = self.hand_detector.get_hand_orientation(lm_list)
                
                # Recognize letter
                letter = self.alphabet_recognizer.recognize_letter(fingers, hand_orientation)
                
                # Add letter to word former
                self.word_former.add_letter(letter)
                
                # Draw hand information
                img = self.draw_hand_info(img, lm_list, fingers, letter, hand_orientation)
            else:
                # No hand detected
                cv2.putText(img, "No hand detected", (10, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, self.colors['red'], 2)
            
            # Create UI panel
            img = self.create_ui_panel(img)
            
            # Display the image
            cv2.imshow("Sign Language Detector", img)
            
            # Handle keyboard input
            key = cv2.waitKey(1) & 0xFF
            
            if key == ord('q'):
                break
            elif key == ord(' '):  # Space key
                self.word_former.add_space()
            elif key == 13:  # Enter key
                self.word_former.finish_word()
            elif key == ord('c'):  # Clear current word
                self.word_former.clear_current_word()
            elif key == ord('r'):  # Reset all
                self.word_former.reset()
            elif key == ord('i'):  # Toggle instructions
                self.show_instructions = not self.show_instructions
        
        # Cleanup
        cap.release()
        cv2.destroyAllWindows()
        
        # Print final results
        print("\nFinal Results:")
        print("Completed words:", self.word_former.get_completed_words())
        print("Full text:", self.word_former.get_full_text())

def main():
    """
    Main function to run the sign language detector
    """
    detector = SignLanguageDetector()
    detector.run()

if __name__ == "__main__":
    main()
