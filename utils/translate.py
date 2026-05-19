from googletrans import Translator

translator = Translator()

def translate_text(text, language):
    if not text:
        return "No text to translate"

    translated = translator.translate(text, dest=language)

    return translated.text