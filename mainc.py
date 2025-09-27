import os
from gtts import gTTS

def text_to_speech_with_gtts(input_text, output_filepath):
    language = "en"
    audioobj=gTTS(
        text=input_text,
        lang=language,
        slow=False
    )
    audioobj.save(output_filepath)

input_text="Hello pranshu tiwari, I am your AI assistant. How can I help you today?"
text_to_speech_with_gtts(input_text=input_text, output_filepath="gtts_testing.mp3")

import elevenlabs
from elevenlabs import ElevenLabs
def text_to_speech_with_elevenlabs(input_text, output_filepath):
    ELEVENLABS_API_KEY = os.environ.get("ELEVENLABS_API_KEY")
    client = ElevenLabs(api_key=ELEVENLABS_API_KEY)
    audio=client.genrate(
        text=input_text,
        voice="Bella",
        output_format="mp3",
        model="eleven_monolingual_v1",
        
    )
    elevenlabs.save(audio, output_filepath)


