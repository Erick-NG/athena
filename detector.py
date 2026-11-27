
import sherpa_onnx
import sounddevice as sd

RUTA_MODELO = "modelos/sherpa-onnx-kws-zipformer-gigaspeech-3.3M-2024-01-01"

detector = sherpa_onnx.KeywordSpotter(
    tokens=f"{RUTA_MODELO}/tokens.txt",
    encoder=f"{RUTA_MODELO}/encoder-epoch-12-avg-2-chunk-16-left-64.int8.onnx",
    decoder=f"{RUTA_MODELO}/decoder-epoch-12-avg-2-chunk-16-left-64.int8.onnx",
    joiner=f"{RUTA_MODELO}/joiner-epoch-12-avg-2-chunk-16-left-64.int8.onnx",
    keywords_file="modelos/keywords.txt",
    num_threads=2,
    sample_rate=16000,
    feature_dim=80,
    keywords_score=1.5,
    keywords_threshold=0.25,
    provider="cpu"
)


def esperar_activacion():

    print("\nAthena está esperando que digas su nombre...")

    stream = detector.create_stream()

    with sd.InputStream(
        device=0,
        channels=1,
        dtype="float32",
        samplerate=16000
    ) as microfono:

        while True:

            audio, overflow = microfono.read(1600)

            stream.accept_waveform(16000, audio.reshape(-1))

            while detector.is_ready(stream):

                detector.decode_stream(stream)

                resultado = detector.get_result(stream)

                if resultado:
                    print("¡Athena detectada!", resultado)

                    detector.reset_stream(stream)

                    return
