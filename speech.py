from gtts import gTTS


def text_to_speech(text, language_code):
    tts = gTTS(text=text, lang=language_code)

    output_file = "output/output.mp3"
    tts.save(output_file)

    return output_file