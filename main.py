Modes = {   ("explain", "Wyjaśnij pojęcie"),
    ("summary", "Streść tekst"),
    ("rewrite", "Przeredaguj tekst")}


def menu():
    """Funkcja wyświetlająca wszystkie tryby dostępne w programie"""

    print("Wybierz tryb:")
    for i in range(len(Modes)):
        print(f"{i + 1}. {list(Modes)[i][1]}")


def main():
    """Funkcja zaczynająca cały program"""
    print("Witaj w mini prompt!!!")
    print()
    menu()

main()