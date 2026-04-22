
import asyncio

import edge_tts

VOICE = "en-GB-SoniaNeural"
INPUT_FILE = "input.txt"
OUTPUT_FILE = "output.mp3"

async def convert():
    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        text = file.read()

    print("Converting to MP3, please wait...")
    communicate = edge_tts.Communicate(text, voice="en-GB-RyanNeural")
    await communicate.save(OUTPUT_FILE)
    print("Done! → output.mp3")

asyncio.run(convert())