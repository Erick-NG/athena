import sounddevice as sd

print("Habla durante 5 segundos...")

audio = sd.rec(
    int(5 * 16000),
    samplerate=16000,
    channels=1,
    dtype="float32",
    device=0
)

sd.wait()

print("Grabación terminada.")
print("Audio capturado:", audio.shape)