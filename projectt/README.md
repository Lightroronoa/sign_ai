# Sign Language Alphabet Detector

A Python application that detects single alphabets from American Sign Language (ASL) using OpenCV and MediaPipe, and converts them into words in real-time.

## Features

- **Real-time Hand Detection**: Uses MediaPipe to detect and track hand landmarks
- **ASL Alphabet Recognition**: Recognizes all 26 letters of the American Sign Language alphabet
- **Word Formation**: Converts detected letters into words with intelligent timing
- **Interactive UI**: Clean interface showing current letter, word, and completed text
- **Keyboard Controls**: Easy-to-use keyboard shortcuts for word management

## Requirements

- Python 3.7 or higher
- Webcam or camera device
- Windows, macOS, or Linux

## Installation

1. **Clone or download the project files**

2. **Install required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python sign_language_detector.py
   ```

## Usage

### Basic Operation

1. **Start the application** - The camera feed will open with the UI panel on the right
2. **Position your hand** in front of the camera
3. **Make ASL letter signs** - Hold each letter for 2 seconds to add it to the current word
4. **Use keyboard controls** to manage words and text

### Keyboard Controls

- **SPACE**: Add a space to the current word
- **ENTER**: Finish the current word and add it to completed words
- **C**: Clear the current word being formed
- **R**: Reset all text (clear current word and completed words)
- **I**: Toggle instruction display
- **Q**: Quit the application

### ASL Letter Signs

The application recognizes the following ASL alphabet signs:

- **A**: Fist with all fingers closed
- **B**: All fingers up except thumb
- **C**: C shape with thumb and index finger
- **D**: Index finger up, other fingers closed
- **E**: All fingers down except pinky slightly up
- **F**: Thumb touching index finger, other fingers up
- **G**: Index finger pointing out, thumb up
- **H**: Index and middle fingers up together
- **I**: Pinky finger up, other fingers closed
- **J**: Pinky up with J motion
- **K**: Index and middle fingers up, thumb between them
- **L**: Index finger and thumb up (L shape)
- **M**: All fingers down, thumb between ring and pinky
- **N**: All fingers down, thumb between middle and ring
- **O**: Thumb and index finger forming a circle
- **P**: Index, middle, and ring fingers up
- **Q**: Index finger pointing out, thumb up
- **R**: Index and middle fingers crossed
- **S**: Fist
- **T**: Thumb between index and middle fingers
- **U**: Index and middle fingers up together
- **V**: Index and middle fingers up in V shape
- **W**: Index, middle, and ring fingers up
- **X**: Index finger bent
- **Y**: Pinky and thumb out, other fingers closed
- **Z**: Index finger pointing out with Z motion

## File Structure

```
projectt/
├── sign_language_detector.py    # Main application
├── hand_detector.py             # Hand detection using MediaPipe
├── alphabet_recognizer.py       # ASL alphabet recognition logic
├── word_former.py              # Word formation and management
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## How It Works

1. **Hand Detection**: MediaPipe detects hand landmarks in real-time from the camera feed
2. **Finger Analysis**: The system analyzes finger positions to determine which fingers are up or down
3. **Letter Recognition**: Based on finger patterns, the system matches against known ASL letter patterns
4. **Word Formation**: Detected letters are held for 2 seconds before being added to the current word
5. **Text Management**: Users can add spaces, finish words, and manage the text using keyboard controls

## Technical Details

### Hand Detection
- Uses MediaPipe's hand detection model
- Tracks 21 hand landmarks per hand
- Supports detection of up to 2 hands simultaneously

### Alphabet Recognition
- Based on finger position patterns (thumb, index, middle, ring, pinky)
- Uses Hamming distance for pattern matching
- Allows for 1 finger difference to account for detection variations

### Word Formation
- Implements a buffer system to smooth out letter detection
- Uses timing-based letter addition (2-second hold time)
- Provides real-time feedback on current letter and word status

## Troubleshooting

### Common Issues

1. **Camera not detected**: Make sure your camera is connected and not being used by another application
2. **Poor letter recognition**: Ensure good lighting and clear hand visibility
3. **Slow performance**: Close other applications to free up system resources

### Tips for Better Recognition

- Use good lighting conditions
- Keep your hand clearly visible in the camera frame
- Make clear, distinct ASL letter signs
- Hold letters steady for the full 2-second duration
- Position your hand at a comfortable distance from the camera

## Future Enhancements

- Support for numbers and common words
- Improved accuracy with machine learning models
- Support for different sign language variants
- Voice output for completed words
- Save and load text functionality

## Contributing

Feel free to contribute to this project by:
- Improving letter recognition accuracy
- Adding support for more sign language features
- Enhancing the user interface
- Adding new functionality

## License

This project is open source and available under the MIT License.

## Acknowledgments

- MediaPipe team for the excellent hand detection framework
- OpenCV community for computer vision tools
- American Sign Language community for sign language resources
