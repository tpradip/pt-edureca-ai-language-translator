from gtts import gTTS
import os


def text_to_speech(text, language_code):
    os.makedirs("output", exist_ok=True)

    output_file = "output/output.mp3"

    tts = gTTS(text=text, lang=language_code)
    tts.save(output_file)

    return output_file