from gtts import gTTS
import os
import uuid

def generate_voice(text, lang='en'):
    """
    Converts given text into an MP3 voice file and returns file path.
    """
    try:
        filename = f"voice_{uuid.uuid4().hex}.mp3"
        filepath = os.path.join('media', filename)

        # Ensure media directory exists
        os.makedirs('media', exist_ok=True)

        tts = gTTS(text=text, lang=lang)
        tts.save(filepath)
        return filepath
    except Exception as e:
        return None
