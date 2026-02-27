from groq import Groq
import sounddevice as sd
import soundfile as sf
import tempfile
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def listen(duration=10, sample_rate=16000):
    print("\n🎙️  Listening... (speak now)")
    
    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype='int16'
    )
    sd.wait()
    print("✅ Done listening")

    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        temp_path = f.name
        sf.write(temp_path, recording, sample_rate)

    with open(temp_path, "rb") as audio_file:
        transcription = client.audio.transcriptions.create(
            model="whisper-large-v3-turbo",
            file=audio_file,
            response_format="text"
        )

    os.unlink(temp_path)
    return transcription