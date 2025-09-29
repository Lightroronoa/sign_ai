import time
from collections import deque

class WordFormer:
    def __init__(self, hold_time=2.0, max_word_length=20):
        """
        Initialize the word former
        
        Args:
            hold_time: Time in seconds to hold a letter before adding it to the word
            max_word_length: Maximum length of a word
        """
        self.hold_time = hold_time
        self.max_word_length = max_word_length
        self.current_letter = None
        self.letter_start_time = None
        self.current_word = []
        self.completed_words = []
        self.letter_buffer = deque(maxlen=5)  # Buffer to smooth out letter detection
        
    def add_letter(self, letter):
        """
        Add a letter to the word formation process
        
        Args:
            letter: The detected letter
        """
        if letter == 'Unknown':
            return
        
        # Add letter to buffer
        self.letter_buffer.append(letter)
        
        # Get the most common letter in the buffer
        most_common_letter = max(set(self.letter_buffer), key=self.letter_buffer.count)
        
        # If this is a new letter, start timing
        if most_common_letter != self.current_letter:
            self.current_letter = most_common_letter
            self.letter_start_time = time.time()
        
        # Check if we've held the letter long enough
        if (self.letter_start_time and 
            time.time() - self.letter_start_time >= self.hold_time and
            len(self.current_word) < self.max_word_length):
            
            # Add letter to current word if it's not already the last letter
            if not self.current_word or self.current_word[-1] != most_common_letter:
                self.current_word.append(most_common_letter)
                print(f"Added letter: {most_common_letter}")
                print(f"Current word: {''.join(self.current_word)}")
            
            # Reset timing
            self.letter_start_time = None
    
    def add_space(self):
        """
        Add a space to the current word (for word separation)
        """
        if self.current_word:
            self.current_word.append(' ')
    
    def finish_word(self):
        """
        Finish the current word and add it to completed words
        """
        if self.current_word:
            word = ''.join(self.current_word).strip()
            if word:
                self.completed_words.append(word)
                print(f"Completed word: {word}")
            self.current_word = []
            self.current_letter = None
            self.letter_start_time = None
            self.letter_buffer.clear()
    
    def delete_last_letter(self):
        """
        Delete the last letter from the current word
        """
        if self.current_word:
            self.current_word.pop()
            print(f"Deleted letter. Current word: {''.join(self.current_word)}")
    
    def clear_current_word(self):
        """
        Clear the current word being formed
        """
        self.current_word = []
        self.current_letter = None
        self.letter_start_time = None
        self.letter_buffer.clear()
        print("Cleared current word")
    
    def get_current_word(self):
        """
        Get the current word being formed
        
        Returns:
            current_word: String of the current word
        """
        return ''.join(self.current_word)
    
    def get_completed_words(self):
        """
        Get all completed words
        
        Returns:
            completed_words: List of completed words
        """
        return self.completed_words.copy()
    
    def get_full_text(self):
        """
        Get the full text including current word and completed words
        
        Returns:
            full_text: String of all text
        """
        completed_text = ' '.join(self.completed_words)
        current_text = self.get_current_word()
        
        if completed_text and current_text:
            return f"{completed_text} {current_text}"
        elif completed_text:
            return completed_text
        else:
            return current_text
    
    def reset(self):
        """
        Reset the word former (clear all words)
        """
        self.current_word = []
        self.completed_words = []
        self.current_letter = None
        self.letter_start_time = None
        self.letter_buffer.clear()
        print("Reset word former")
    
    def get_status(self):
        """
        Get the current status of the word former
        
        Returns:
            status: Dictionary with current status information
        """
        return {
            'current_letter': self.current_letter,
            'current_word': self.get_current_word(),
            'completed_words': self.get_completed_words(),
            'full_text': self.get_full_text(),
            'letter_hold_time': time.time() - self.letter_start_time if self.letter_start_time else 0
        }
