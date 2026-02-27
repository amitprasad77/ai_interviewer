from elevenlabs.client import ElevenLabs
from elevenlabs import stream
import os
from dotenv import load_dotenv

load_dotenv()

client = ElevenLabs(api_key=os.getenv("ELEVENLABS_API_KEY"))

# def speak(text):
#     audio = client.text_to_speech.convert(
#         voice_id="JBFqnCBsd6RMkjVDRTpX",
#         text=text,
#         model_id="eleven_turbo_v2",
#         output_format="mp3_44100_128"
#     )
def speak(text):
    audio = client.text_to_speech.convert(
        #voice_id="21m00Tcm4TlvDq8ikWAM",  # Rachel — default ElevenLabs voice
        voice_id="JBFqnCBsd6RMkjVDRZzb",
        text=text,
        model_id="eleven_turbo_v2",
        output_format="mp3_44100_128"
    )
    
    # Save to temp file and play
    import tempfile
    import subprocess
    
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as f:
        for chunk in audio:
            f.write(chunk)
        temp_path = f.name
    
    subprocess.run(["afplay", temp_path])  # afplay is built into macOS
    os.unlink(temp_path)