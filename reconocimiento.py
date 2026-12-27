import os
import sys
from functools import lru_cache
from pathlib import Path

import sounddevice as sd


DURACION = 4
FRECUENCIA = 16000

MODELO = "mlx-community/whisper-tiny"
MODELO_WINDOWS = "small"

_directorios_dll = []


@lru_cache(maxsize=1)
def _modelo_windows():
    """Carga el modelo una sola vez utilizando la GPU."""

    nvidia = Path(sys.prefix) / "Lib" / "site-packages" / "nvidia"

    rutas = [
        str(p) for p in sorted(nvidia.glob("*/bin"))
        if p.is_dir()
    ]

    for ruta in rutas:
        _directorios_dll.append(os.add_dll_directory(ruta))

    if rutas:
        os.environ["PATH"] = os.pathsep.join(
            rutas + [os.environ.get("PATH", "")]
        )

    from faster_whisper import WhisperModel

    return WhisperModel(
        MODELO_WINDOWS,
        device="cuda",
        compute_type="float16",
        local_files_only=True
    )


def transcribir(audio):
    """Convierte el audio a texto según el sistema operativo."""

    if sys.platform == "win32":

        segmentos, _ = _modelo_windows().transcribe(
            audio,
            language="es"
        )

        return "".join(
            segmento.text for segmento in segmentos
        ).strip()

    if sys.platform == "darwin":

        import mlx_whisper

        resultado = mlx_whisper.transcribe(
            audio,
            path_or_hf_repo=MODELO,
            language="es",
            verbose=False
        )

        return resultado["text"].strip()

    raise RuntimeError(
        f"Sistema operativo no compatible: {sys.platform}"
    )


def _microfono_windows():
    """Busca automáticamente el micrófono mediante WASAPI."""

    nombre = os.environ.get(
        "ATHENA_MIC",
        "Galaxy Buds3 FE"
    ).strip()

    interfaces = sd.query_hostapis()

    for indice, dispositivo in enumerate(sd.query_devices()):

        if dispositivo["max_input_channels"] < 1:
            continue

        interfaz = interfaces[dispositivo["hostapi"]]["name"]

        if (
            interfaz == "Windows WASAPI"
            and nombre.casefold() in dispositivo["name"].casefold()
        ):
            return indice

    raise RuntimeError(
        f"No se encontró el micrófono WASAPI de {nombre}. "
        "Verifica que esté conectado."
    )


def _grabar_windows():
    """Captura audio utilizando WASAPI."""

    print("Preparando micrófono...", flush=True)

    with sd.InputStream(
        device=_microfono_windows(),
        samplerate=FRECUENCIA,
        channels=1,
        dtype="float32"
    ) as stream:

        # Tiempo de inicialización del micrófono Bluetooth
        stream.read(2 * FRECUENCIA)

        print("Habla ahora. Tienes 6 segundos...", flush=True)

        audio, desborde = stream.read(6 * FRECUENCIA)

    if desborde:
        print("Se perdieron muestras durante la grabación.")

    return audio[:, 0].copy()


def escuchar():
    """Graba y transcribe un comando de voz."""

    if sys.platform == "win32":

        audio = _grabar_windows()

    else:

        print(
            f"\nHabla ahora. Tienes {DURACION} segundos...",
            flush=True
        )

        grabacion = sd.rec(
            int(DURACION * FRECUENCIA),
            samplerate=FRECUENCIA,
            channels=1,
            dtype="float32"
        )

        sd.wait()

        audio = grabacion[:, 0]

    print("Procesando tu voz...", flush=True)

    texto = transcribir(audio)

    print("Reconocido:", texto or "(sin texto)")

    return texto


if __name__ == "__main__":
    escuchar()