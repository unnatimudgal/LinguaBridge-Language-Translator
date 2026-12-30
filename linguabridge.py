from deep_translator import GoogleTranslator

languages = {
    1: ("English", "en"),
    2: ("Hindi", "hi"),
    3: ("French", "fr"),
    4: ("Spanish", "es"),
    5: ("German", "de"),
    6: ("Japanese", "ja"),
    7: ("Chinese", "zh-CN"),
    8: ("Arabic", "ar")
}

history = []


def welcome():
    print("\n================================")
    print("  LINGUABRIDGE")
    print("  Smart Language Translator")
    print("================================")


def show_languages():
    print("\nAVAILABLE LANGUAGES")
    for number, language in languages.items():
        print(f"{number}. {language[0]}")


def translate_text():
    show_languages()

    text = input("\nEnter the text to translate: ")

    if not text.strip():
        print("Please enter some text.")
        return

    try:
        choice = int(input("Select target language number: "))

        if choice not in languages:
            print("Invalid language choice.")
            return

        language_name, language_code = languages[choice]

        print("\nTranslating your text...")

        translated = GoogleTranslator(
            source="auto",
            target=language_code
        ).translate(text)

        print("\nOriginal Text:", text)
        print("Translated Text:", translated)

        history.append({
            "original": text,
            "translated": translated,
            "language": language_name
        })

    except ValueError:
        print("Please enter a valid number.")

    except Exception as e:
        print("\nTranslation Error:", e)


def show_history():
    print("\nTRANSLATION HISTORY")

    if not history:
        print("No translation history available.")
        return

    for item in history:
        print("\nOriginal:", item["original"])
        print("Translated:", item["translated"])
        print("Language:", item["language"])


def main():
    welcome()

    while True:
        print("\nMAIN MENU")
        print("1. Translate Text")
        print("2. View Translation History")
        print("3. Show Available Languages")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            translate_text()

        elif choice == "2":
            show_history()

        elif choice == "3":
            show_languages()

        elif choice == "4":
            print("\nThank you for using LinguaBridge!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()