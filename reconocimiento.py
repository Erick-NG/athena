
import sounddevice as sd
import mlx_whisper

DURACION = 4
FRECUENCIA = 16000

MODELO = "mlx-community/whisper-tiny"

def escuchar():

    print("\nHabla ahora. Tienes 7 segundos...")

    audio = sd.rec(
        int(DURACION * FRECUENCIA),
        samplerate=FRECUENCIA,
        channels=1,
        dtype="float32",
        device=0
    )

    sd.wait()

    print("Procesando tu voz...")

    audio = audio[:, 0]

    resultado = mlx_whisper.transcribe(
        audio,
        path_or_hf_repo=MODELO,
        language="es",
        verbose=False
    )

    texto = resultado["text"].strip()

    print("Reconocido:", texto)

    return texto


if __name__ == "__main__":
    escuchar()
