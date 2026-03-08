import sounddevice as sd
import numpy as np
import matplotlib.pyplot as plt

duration = 3
sample_rate = 16000
print("start recording...")
audio = sd.rec(
    int(duration*sample_rate),
    samplerate = sample_rate,
    channels = 1
)
sd.wait()
print("recording is finished.")
print(type(audio))
print(audio.shape)
print(audio[:10])
plt.plot(audio)
plt.show()