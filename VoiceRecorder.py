import sounddevice as sd
from scipy.io.wavfile import write
import time

freq = 44100
t=3

duration = int(input("How long should the recording be? (In seconds): "))
input("Press Enter to start recording...")
print(f"The {duration} seconds recording starts now...")

while t>0:
    print(t, end="\r")
    time.sleep(1)
    t -= 1

print("𝑅𝑒𝒸𝑜𝓇𝒹𝒾𝓃𝑔")

recording = sd.rec(int(duration * freq),
                 samplerate=freq, channels=2)
sd.wait()

name = str(input("Choose the name of your recording: "))
write(f"{name}.wav", freq, recording)

play = str(input("Would you like to play the recording now? (y/n): "))
if play.strip().lower() == "y":
    sd.play(recording, freq)
    sd.wait()

print("𝒯𝒽𝒶𝓃𝓀 𝓎𝑜𝓊 𝒻𝑜𝓇 𝓊𝓈𝒾𝓃𝑔 𝑀𝑒𝓇𝓎𝓁𝓈 𝓋𝑜𝒾𝒸𝑒 𝓇𝑒𝒸𝑜𝓇𝒹𝑒𝓇. 𝒴𝑜𝓊 𝒸𝒶𝓃 𝒻𝒾𝓃𝒹 𝓎𝑜𝓊𝓇 𝓇𝑒𝒸𝑜𝓇𝒹𝒾𝓃𝑔 𝒾𝓃 𝓉𝒽𝑒 𝓈𝒶𝓂𝑒 𝒻𝑜𝓁𝒹𝑒𝓇 𝒶𝓈 𝓉𝒽𝑒 𝓇𝑒𝒸𝑜𝓇𝒹𝑒𝓇")
