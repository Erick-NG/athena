# Athena – Local Voice Assistant

Athena is an experimental personal voice assistant built with Python. It combines wake-word detection, speech recognition, a local language model, and text-to-speech to provide a voice-based interaction experience.

## Features

- Wake-word detection using Sherpa-ONNX.
- Spanish speech recognition using MLX Whisper.
- Local AI responses powered by Ollama and Qwen3.
- Voice synthesis using Microsoft Edge TTS.
- Web search integration.
- Conversation history.

## Technologies

- Python
- Sherpa-ONNX
- MLX Whisper
- Ollama
- Qwen3
- Edge TTS

## Requirements

- macOS with Apple Silicon.
- Python 3.11 or compatible version.
- Ollama installed.
- Qwen3 model available through Ollama.
- Internet connection for Edge TTS and web searches.

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd mi-asistente
```

Create and activate a Conda environment:

```bash
conda create -n ares python=3.11
conda activate ares
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Download the required Ollama model:

```bash
ollama pull qwen3:8b
```

## Running Athena

```bash
python asistente.py
```

## Project Status

Athena is an ongoing personal project and is currently experimental. Its recognition accuracy, wake-word detection, and overall behavior are still being improved.

## Hardware

Developed and tested on a MacBook Air with Apple Silicon M4 and 16 GB unified memory.

## License

This project uses third-party software and models with their respective licenses. Please refer to their original repositories for licensing information.