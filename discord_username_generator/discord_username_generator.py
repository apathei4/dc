#!/usr/bin/env python3
# Discord Username Generator — gratuit, bibliothèque standard uniquement.
# Génère des idées de pseudos conformes au format général Discord.
# IMPORTANT : ce script ne confirme PAS la disponibilité sur Discord.

import random
import re
from pathlib import Path

ADJECTIVES = [
    "blue", "dark", "silent", "rapid", "cosmic", "frost", "lucky", "tiny",
    "wild", "soft", "neon", "solar", "pixel", "mystic", "urban", "cloud",
    "ghost", "nova", "chill", "hyper", "velvet", "shadow", "bright", "storm"
]
NOUNS = [
    "wolf", "fox", "moon", "star", "byte", "ninja", "raven", "dream",
    "wave", "comet", " tiger", "echo", "spark", "void", " panda", "drift",
    "orbit", "spirit", "blaze", "fable", "viper", "frog", "cloud", "pixel"
]
# Nettoyage des espaces accidentels dans la liste.
NOUNS = [word.strip() for word in NOUNS]

def valid_format(name: str) -> bool:
    """Vérifie les contraintes de format usuelles des noms d'utilisateur Discord."""
    if not 2 <= len(name) <= 32:
        return False
    if not re.fullmatch(r"[a-z0-9._]+", name):
        return False
    if name.startswith(".") or name.endswith(".") or ".." in name:
        return False
    return True

def make_candidates(count: int, min_len: int, max_len: int,
                    use_digits: bool, style: str) -> list[str]:
    results = set()
    attempts = max(count * 30, 500)

    for _ in range(attempts):
        if len(results) >= count:
            break

        if style == "mots":
            a = random.choice(ADJECTIVES)
            n = random.choice(NOUNS)
            separator = random.choice(["", "_", "."])
            candidate = a + separator + n
        elif style == "court":
            alphabet = "abcdefghijklmnopqrstuvwxyz"
            candidate = "".join(random.choices(alphabet, k=random.randint(min_len, max_len)))
        else:  # mix
            if random.random() < 0.65:
                a = random.choice(ADJECTIVES)
                n = random.choice(NOUNS)
                candidate = a + random.choice(["", "_", "."]) + n
            else:
                alphabet = "abcdefghijklmnopqrstuvwxyz"
                candidate = "".join(random.choices(alphabet, k=random.randint(min_len, max_len)))

        if use_digits and random.random() < 0.65:
            candidate += str(random.randint(0, 9999))

        if min_len <= len(candidate) <= max_len and valid_format(candidate):
            results.add(candidate)

    return sorted(results)

def ask_int(prompt, default, minimum, maximum):
    while True:
        raw = input(f"{prompt} [{default}] : ").strip()
        if not raw:
            return default
        try:
            value = int(raw)
            if minimum <= value <= maximum:
                return value
        except ValueError:
            pass
        print(f"Entre un nombre entre {minimum} et {maximum}.")

def main():
    print("\n" + "=" * 54)
    print("       DISCORD USERNAME GENERATOR — GRATUIT")
    print("=" * 54)
    print("Génère des idées de pseudos. La disponibilité n'est pas vérifiée.\n")

    count = ask_int("Combien de pseudos générer ?", 100, 1, 10000)
    min_len = ask_int("Longueur minimale", 4, 2, 32)
    max_len = ask_int("Longueur maximale", 16, min_len, 32)

    print("\nStyle :")
    print("  1. Mots (ex. silent_wolf)")
    print("  2. Courts/aléatoires (ex. qvexra)")
    print("  3. Mixte")
    style_choice = input("Choix [3] : ").strip() or "3"
    style = {"1": "mots", "2": "court", "3": "mix"}.get(style_choice, "mix")

    digits_answer = input("Ajouter parfois des chiffres ? (O/n) [O] : ").strip().lower()
    use_digits = digits_answer not in ("n", "non")

    names = make_candidates(count, min_len, max_len, use_digits, style)
    if not names:
        print("\nAucun résultat avec ces réglages. Essaie une plage de longueur plus large.")
        return

    output = Path("pseudos_discord.txt")
    output.write_text("\n".join(names) + "\n", encoding="utf-8")

    print(f"\n{len(names)} pseudos générés :\n")
    for name in names[:30]:
        print("  " + name)
    if len(names) > 30:
        print(f"  ... et {len(names) - 30} autres dans le fichier.")

    print(f"\nFichier enregistré ici : {output.resolve()}")
    print("\nPour vérifier un pseudo, essaie-le dans les paramètres de ton compte Discord.")
    print("Ne partage jamais ton mot de passe ou ton token Discord avec un checker.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nArrêt demandé.")
