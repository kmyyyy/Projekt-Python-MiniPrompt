# Projekt-Python-MiniPrompt


## Konfiguracja API

Projekt korzysta z Google Gemini API i biblioteki requests.

1. Zainstaluj biblioteki poleceniem `python -m pip install -r requirements.txt`.
2. Wygeneruj klucz API na stronie https://aistudio.google.com/apikey.
3. Ustaw lokalną zmienną środowiskową LLM_API_KEY.
4. Klucza API nie należy umieszczać w repozytorium.

## Tryb Rewrite

Dostępne style przeredagowania tekstu:

- formal - styl formalny
- casual - styl swobodny
- short - skrócona wersja tekstu

Tryb można uruchomić niezależnie od menu poleceniem:

`python -m modes.rewrite`

## Testowanie

Testy klienta API oraz trybu Rewrite można uruchomić poleceniem:

`python -m unittest -v test_miniprompt`

Testy wykorzystują symulowane odpowiedzi API i nie wymagają prawdziwego klucza.
