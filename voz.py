
import asyncio
import edge_tts
import os

VOICE = "es-MX-DaliaNeural"

async def generar_audio(texto):
    communicate = edge_tts.Communicate(texto, VOICE)
    await communicate.save("athena.mp3")

def hablar(texto):
    asyncio.run(generar_audio(texto))
    os.system("afplay athena.mp3")
