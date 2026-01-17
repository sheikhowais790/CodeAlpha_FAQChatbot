from deep_translator import GoogleTranslator

print("=== Language Translator ===")

while True:
    text = input("Enter text to translate (or 'exit' to quit): ")
    if text.lower() == "exit":
        break

    src = input("Source language code (e.g., 'en' for English): ")
    dest = input("Target language code (e.g., 'es' for Spanish): ")

    try:
        translated = GoogleTranslator(source=src, target=dest).translate(text)
        print(f"Translated Text: {translated}\n")
    except Exception as e:
        print("Error:", e)
