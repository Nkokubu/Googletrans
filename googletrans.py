from deep_translator import GoogleTranslator

text = input("Enter text to translate: ")
target = input("Enter target language code (e.g., en, ja, fr): ")
translated = GoogleTranslator(source='auto', target=target).translate(text)

print(f"Translated: {translated}")
