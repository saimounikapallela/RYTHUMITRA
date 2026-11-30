
import math
import wave
import struct

sample_rate = 44100
duration = 1.2
frequency = 880

with wave.open("bell.wav", "w") as audio:
    audio.setnchannels(1)
    audio.setsampwidth(2)
    audio.setframerate(sample_rate)

    for i in range(int(sample_rate * duration)):
        t = i / sample_rate
        fade = max(0, 1 - t / duration)
        sound = math.sin(2 * math.pi * frequency * t)
        sample = int(12000 * fade * sound)

        audio.writeframes(struct.pack("<h", sample))

print("Bell sound created successfully!")
