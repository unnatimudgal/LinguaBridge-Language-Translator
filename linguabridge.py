import urllib.request
import urllib.parse
import json

languages = {
    1: ("Hindi", "hi"),
    2: ("French", "fr"),
    3: ("Spanish", "es"),
    4: ("German", "de"),
    5: ("Japanese", "ja"),
    6: ("Chinese", "zh-CN"),
    7: ("Arabic", "ar")
}

history = []


def welcome():
    print("\n==============================")
    print("       LINGUABRIDGE")
    print("   Smart Language Translator")
    print("==============================")


def show_languages():
    print("\nAVAILABLE LANGUAGES")
    for number, language in languages.items():
        print(number, ".", language[0])


def translate_text():
    show_languages()

    text = input("\nEnter English text: ")

    if not text.strip():
        print("Please enter some text.")
        return

    try:
        choice = int(input("Select target language: "))

        if choice not in languages:
            print("Invalid language choice.")
            return

        language_name, language_code = languages[choice]

        print("\nTranslating...")

        params = urllib.parse.urlencode({
            "q": text,
            "langpair": "en|" + language_code
        })

        url = "https://api.mymemory.translated.net/get?" + params

        request = urllib.request.Request(
            url,
            headers={"User-Agent": "LinguaBridge/1.0"}
        )

        with urllib.request.urlopen(request, timeout=20) as response:
            data = json.loads(response.read().decode("utf-8"))

        translated = data["responseData"]["translatedText"]

        print("\nOriginal Text:", text)
        print("Translated Text:", translated)

        history.append({
            "original": text,
            "translated": translated,
            "language": language_name
        })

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
