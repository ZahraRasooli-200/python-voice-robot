Simple Voice Robot (Practice Project)

This is a small practice project made to learn:
Basic speech recognition with Vosk
Working with Turtle and Pygame
Simple intent detection using keywords
Using threads in Python
This project is only for learning purposes and does not implement advanced logic or complex features.

What This Project Does？
There are two simple versions:
⃣Turtle Version
Records 5 seconds of audio
Converts speech to text

Checks for simple words like:
left
right
forward
stop
Moves a Turtle object based on detected word
The intent detection is very basic and only uses simple if statements.

⃣ Pygame Version
Listens to voice continuously
Uses a separate thread for voice processing
Draws a simple triangle as a robot
Changes direction or moves based on detected keywords
There is no advanced AI or NLP.
It only checks if certain words exist in the recognized text.

Requirements:
pip install vosk sounddevice pygame numpy
You also need to download a Vosk English model and update its path inside the code.

Limitations:
Recognition accuracy depends on microphone quality
Intent detection is very simple (keyword-based)
No error handling for complex speech
Not optimized for performance
Not optimized for performance
Made only for experimentation and learning
Purpose

The goal of this project was to understand:
How speech recognition works in Python
How to connect voice input to program logic
How basic real-time systems are structured
This is a beginner-level practice project.