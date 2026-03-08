import pygame
import json
import sounddevice as sd
from vosk import Model, KaldiRecognizer
import queue
import threading

model = Model(r"C:\Users\My device\Desktop\vosk-model-small-en-us-0.15")
rec = KaldiRecognizer(model, 16000)
q = queue.Queue()
def callback(indata, frames, time, status):
    q.put(bytes(indata))

#pygame setup
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Voice Robot")
clock = pygame.time.Clock()

#robot
x, y = WIDTH//2, HEIGHT//2
angle = 0
speed = 5

#voice thread
def handle_intent(text):
    print("intent:", text)
def listen_voice():
    with sd.RawInputStream(
        samplerate= 16000,
        blocksize= 8000,
        dtype= "int16",
        channels= 1,
        callback= callback):
     while True:
        data = q.get()
        if rec.AcceptWaveform(data):
            result= json.loads(rec.Result())
            text= result.get("text", "")
            print("you said:", text)
            handle_intent(text)

#intent
def handle_intent(text):
    global x, y, angle
    if "left" in text:
        angle += 30
        print("intent: turn left")
    elif "right" in text:
        angle -= 30
        print("intent: turn right")
    elif "forward" in text or "go" in text:
        print("intent: move forward")
        for _ in range(3):
            x += speed*pygame.math.Vector2(1, 0).rotate(-angle).x
            y += speed*pygame.math.Vector2(1, 0).rotate(-angle).y
    elif "stop" in text:
        print("intent: stop")
    else:
        print("intent: unknown")

#start voice
threading.Thread(target=listen_voice, daemon=True).start()

#game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.quit:
            running = False
    screen.fill((30, 30, 30))

    #draw robot
    robot_points = [pygame.math.Vector2(0, -15),
                    pygame.math.Vector2(10, 10),
                    pygame.math.Vector2(-10, 10)
                    ]
    rotated = [p.rotate(angle) + (x, y) for p in robot_points]
    pygame.draw.polygon(screen, (0, 255, 0), rotated)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
    