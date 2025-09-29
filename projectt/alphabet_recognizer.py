import numpy as np

class AlphabetRecognizer:
    def __init__(self):
        """
        Initialize the alphabet recognizer for American Sign Language (ASL)
        """
        self.alphabet_patterns = self._initialize_alphabet_patterns()
    
    def _initialize_alphabet_patterns(self):
        """
        Define finger patterns for each ASL alphabet letter
        Each pattern represents: [Thumb, Index, Middle, Ring, Pinky]
        1 = finger up, 0 = finger down
        """
        return {
            'A': [0, 0, 0, 0, 0],  # Fist
            'B': [0, 1, 1, 1, 1],  # All fingers up except thumb
            'C': [0, 1, 1, 1, 0],  # Index, middle, ring up
            'D': [0, 1, 0, 0, 0],  # Only index finger up
            'E': [0, 0, 0, 0, 1],  # Only pinky up
            'F': [1, 1, 0, 0, 0],  # Thumb and index up
            'G': [1, 1, 0, 0, 0],  # Thumb and index up (similar to F)
            'H': [0, 1, 1, 0, 0],  # Index and middle up
            'I': [0, 0, 0, 0, 1],  # Only pinky up (similar to E)
            'J': [0, 0, 0, 0, 1],  # Only pinky up with movement
            'K': [1, 1, 1, 0, 0],  # Thumb, index, middle up
            'L': [1, 1, 0, 0, 0],  # Thumb and index up (L shape)
            'M': [0, 0, 0, 0, 0],  # Fist with thumb between fingers
            'N': [0, 0, 0, 0, 0],  # Fist with thumb between fingers
            'O': [0, 0, 0, 0, 0],  # Circle shape with thumb and index
            'P': [0, 1, 1, 1, 0],  # Index, middle, ring up
            'Q': [1, 1, 0, 0, 0],  # Thumb and index up
            'R': [0, 1, 1, 0, 0],  # Index and middle crossed
            'S': [0, 0, 0, 0, 0],  # Fist
            'T': [0, 0, 0, 0, 0],  # Fist with thumb between index and middle
            'U': [0, 1, 1, 0, 0],  # Index and middle up
            'V': [0, 1, 1, 0, 0],  # Index and middle up (V shape)
            'W': [0, 1, 1, 1, 0],  # Index, middle, ring up
            'X': [0, 1, 0, 0, 0],  # Index finger bent
            'Y': [0, 0, 0, 0, 1],  # Only pinky up
            'Z': [0, 1, 0, 0, 0],  # Index finger with movement
        }
    
    def recognize_letter(self, fingers, hand_orientation='Right'):
        """
        Recognize the letter based on finger positions
        
        Args:
            fingers: List of finger states [Thumb, Index, Middle, Ring, Pinky]
            hand_orientation: 'Left' or 'Right'
            
        Returns:
            letter: Recognized letter or 'Unknown'
        """
        if len(fingers) != 5:
            return 'Unknown'
        
        # Convert fingers to tuple for comparison
        finger_pattern = tuple(fingers)
        
        # Find the best match
        best_match = 'Unknown'
        min_distance = float('inf')
        
        for letter, pattern in self.alphabet_patterns.items():
            # Calculate Hamming distance
            distance = sum(1 for a, b in zip(finger_pattern, pattern) if a != b)
            
            if distance < min_distance:
                min_distance = distance
                best_match = letter
        
        # Only return a match if the distance is small enough (allowing for some error)
        if min_distance <= 1:  # Allow 1 finger difference
            return best_match
        
        return 'Unknown'
    
    def get_letter_description(self, letter):
        """
        Get a description of how to make the sign for a letter
        
        Args:
            letter: The letter to describe
            
        Returns:
            description: String description of the sign
        """
        descriptions = {
            'A': "Make a fist with all fingers closed",
            'B': "Hold all fingers up except thumb",
            'C': "Form a C shape with thumb and index finger",
            'D': "Point index finger up, other fingers closed",
            'E': "Hold all fingers down except pinky slightly up",
            'F': "Touch thumb to index finger, other fingers up",
            'G': "Point index finger out, thumb up, other fingers closed",
            'H': "Hold index and middle fingers up together",
            'I': "Hold pinky finger up, other fingers closed",
            'J': "Hold pinky up and make a J motion",
            'K': "Hold index and middle fingers up, thumb between them",
            'L': "Hold index finger and thumb up to form L shape",
            'M': "Hold all fingers down, thumb between ring and pinky",
            'N': "Hold all fingers down, thumb between middle and ring",
            'O': "Touch thumb to index finger to form a circle",
            'P': "Hold index, middle, and ring fingers up",
            'Q': "Point index finger out, thumb up",
            'R': "Cross index and middle fingers",
            'S': "Make a fist",
            'T': "Hold thumb between index and middle fingers",
            'U': "Hold index and middle fingers up together",
            'V': "Hold index and middle fingers up in V shape",
            'W': "Hold index, middle, and ring fingers up",
            'X': "Bend index finger, other fingers closed",
            'Y': "Hold pinky and thumb out, other fingers closed",
            'Z': "Point index finger out and make Z motion"
        }
        
        return descriptions.get(letter, "Unknown letter")
    
    def get_all_letters(self):
        """
        Get all available letters
        
        Returns:
            letters: List of all available letters
        """
        return list(self.alphabet_patterns.keys())
