from llm_client import LLMClient


def rewrite(client):

    text = input("Podaj tekst do przeredagowania: ").strip()

    while text == "":
        text = input("Podaj niepusty tekst: ").strip()

    style = input("Wybierz styl (formal/casual/short): ")
    style = style.strip().lower()

    while style not in ("formal", "casual", "short"):
        style = input("Wybierz poprawny styl: ")
        style = style.strip().lower()

    if style == "formal":
        instruction = "Przeredaguj tekst w stylu formalnym."

    elif style == "casual":
        instruction = "Przeredaguj tekst w stylu swobodnym."

    else:
        instruction = "Skróć tekst, zachowując jego sens."

    prompt = (
        instruction
        + " Zadbaj o poprawność językową."
        + " Zachowaj sens i język oryginału."
        + " Nie dodawaj nowych informacji."
        + " Zwróć tylko przeredagowany tekst:\n\n"
        + text
    )

    answer = client.generate(prompt)

    return text, answer


if __name__ == "__main__":

    try:
        client = LLMClient()
        text, answer = rewrite(client)

        print("\nOdpowiedź AI:")
        print(answer)

    except RuntimeError as error:
        print(error)
