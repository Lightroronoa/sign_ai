import cv2
import mediapipe as mp
import numpy as np

class HandDetector:
    def __init__(self, mode=False, max_hands=2, detection_confidence=0.5, tracking_confidence=0.5):
        """
        Initialize the hand detector with MediaPipe
        
        Args:
            mode: If True, runs on a single image, if False runs on video stream
            max_hands: Maximum number of hands to detect
            detection_confidence: Minimum confidence for hand detection
            tracking_confidence: Minimum confidence for hand tracking
        """
        self.mode = mode
        self.max_hands = max_hands
        self.detection_confidence = detection_confidence
        self.tracking_confidence = tracking_confidence
        
        # Initialize MediaPipe hands
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=self.mode,
            max_num_hands=self.max_hands,
            min_detection_confidence=self.detection_confidence,
            min_tracking_confidence=self.tracking_confidence
        )
        self.mp_drawing = mp.solutions.drawing_utils
        
    def find_hands(self, img, draw=True):
        """
        Find hands in the image and return landmarks
        
        Args:
            img: Input image
            draw: Whether to draw hand landmarks on the image
            
        Returns:
            img: Image with hand landmarks drawn (if draw=True)
            results: MediaPipe hand detection results
        """
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(img_rgb)
        
        if self.results.multi_hand_landmarks:
            for hand_landmarks in self.results.multi_hand_landmarks:
                if draw:
                    self.mp_drawing.draw_landmarks(
                        img, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
        
        return img, self.results
    
    def find_position(self, img, hand_no=0, draw=True):
        """
        Find the position of hand landmarks
        
        Args:
            img: Input image
            hand_no: Hand number (0 for first hand, 1 for second)
            draw: Whether to draw landmarks
            
        Returns:
            lm_list: List of landmark positions
        """
        lm_list = []
        
        if self.results.multi_hand_landmarks:
            if hand_no < len(self.results.multi_hand_landmarks):
                my_hand = self.results.multi_hand_landmarks[hand_no]
                
                for id, lm in enumerate(my_hand.landmark):
                    h, w, c = img.shape
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    lm_list.append([id, cx, cy])
                    
                    if draw:
                        cv2.circle(img, (cx, cy), 5, (255, 0, 255), cv2.FILLED)
        
        return lm_list
    
    def get_finger_positions(self, lm_list):
        """
        Determine which fingers are up based on landmark positions
        
        Args:
            lm_list: List of landmark positions
            
        Returns:
            fingers: List of finger states (1 if up, 0 if down)
        """
        fingers = []
        
        if len(lm_list) != 0:
            # Thumb
            if lm_list[4][1] > lm_list[3][1]:  # Right hand
                fingers.append(1)
            else:
                fingers.append(0)
            
            # Other fingers
            finger_tips = [8, 12, 16, 20]  # Index, Middle, Ring, Pinky tips
            finger_pips = [6, 10, 14, 18]  # Index, Middle, Ring, Pinky PIP joints
            
            for i in range(4):
                if lm_list[finger_tips[i]][2] < lm_list[finger_pips[i]][2]:
                    fingers.append(1)
                else:
                    fingers.append(0)
        
        return fingers
    
    def get_hand_orientation(self, lm_list):
        """
        Determine if the hand is left or right
        
        Args:
            lm_list: List of landmark positions
            
        Returns:
            orientation: 'Left' or 'Right'
        """
        if len(lm_list) != 0:
            # Use wrist and middle finger to determine orientation
            wrist_x = lm_list[0][1]
            middle_finger_x = lm_list[9][1]
            
            if middle_finger_x > wrist_x:
                return 'Right'
            else:
                return 'Left'
        
        return 'Unknown'
