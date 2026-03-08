import sounddevice as sd
import json
from vosk import Model, KaldiRecognizer
import turtle
import numpy as np

model = Model(r"C:\Users\My device\Desktop\vosk-model-small-en-us-0.15")
rec = KaldiRecognizer(model, 16000)

print("talk for five second...")

audio = sd.rec(int(5*16000),
samplerate = 16000, channels=1, dtype='int16')
sd.wait()

if rec.AcceptWaveform(audio.tobytes()):
    result = rec.Result()
else:
    result = rec.PartialResult()

print("this is raw output:", result)

data = json.loads(result)
text = data.get("text", "") or data.get("partial", "") 
print("recognized:", text)

robot = turtle.Turtle()

if "left" in text:
    intent = "TURN-LEFT"
elif "right" in text:
    intent = "TURN-RIGHT"
elif "forward" in text:
    intent = "MOVE-FORWARD"
elif "stop" in text:
    intent = "STOP"
else:
    intent = "UNKNOWN"

print("Intent is:", intent)


if intent == "TURN-LEFT":
     robot.left(90)
elif intent == "TURN-RIGHT":
     robot.right(90)
elif intent == "MOVE-FORWARD":
     robot.forward(100)
elif intent == "STOP":
     pass
turtle.mainloop()