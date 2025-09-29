@echo off
echo Starting Sign Language Detector...
echo.
echo Make sure your camera is connected and not being used by another application.
echo.
echo Controls:
echo - Hold ASL letters for 2 seconds to add them to words
echo - SPACE: Add space
echo - ENTER: Finish word
echo - C: Clear current word
echo - R: Reset all
echo - Q: Quit
echo.
pause
C:/Users/Victus/AppData/Local/Programs/Python/Python310/python.exe sign_language_detector.py
pause
