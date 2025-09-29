@echo off
echo Requesting administrator privileges...
echo.
echo This will help ensure camera permissions are granted.
echo.
pause
powershell -Command "Start-Process 'C:/Users/Victus/AppData/Local/Programs/Python/Python310/python.exe' -ArgumentList 'sign_language_detector.py' -Verb RunAs"
