from deep_translator import GoogleTranslator

def translate_content(content, target_lang):
    try:
        translated = {
            key: GoogleTranslator(source='auto', target=target_lang).translate(value)
            for key, value in content.items()
        }
        return translated
    except Exception:
        return {key: f"[{target_lang}] {value}" for key, value in content.items()}
