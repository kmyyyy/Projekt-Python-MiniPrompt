def summary(client):

    while True:
        path = input("Podaj ścieżkę do pliku z tekstem do podsumowania: ").strip().strip('"')

        if path == "":
            print("Nie podano śćieżki do pliku.")
            continue

        try:
            with open(path, encoding="utf-8") as f:
                text = f.read().strip()
        except FileNotFoundError:
            print("Podany plik nie istnieje.")
            continue
        except (OSError, UnicodeDecodeError):
            print("Nie udało się odczytać pliku.")
            continue

        if text == "":
            print("Plik jest pusty.")
            continue
        break



    prompt = (
        "Podsumuj poniższy tekst w maksymalnie 5 zdaniach. "
        "Zachowaj sens i język oryginału. "
        "Nie dodawaj informacji, których nie ma w tekście. "
        "Zwróć tylko streszczenie:\n\n"
        +text
    )

    answer = client.generate(prompt)
    return text, answer


if __name__ == "__main__":
    from llm_client import LLMClient

    try:
        client = LLMClient()
        text, answer = summary(client)
        print("\nOdpowiedź AI:")
        print(answer)
    except RuntimeError as error:
        print(error)

