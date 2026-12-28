
import os
import random
import urllib.request
import urllib.error
import json

ALPHABET = "abcdefghijklmnopqrstuvwxyz0123456789"

def generate_candidates(count=15):
    candidates = set()
    while len(candidates) < count:
        length = random.choice([2, 3])
        name = "".join(random.choices(ALPHABET, k=length))
        candidates.add(name)
    return sorted(candidates)

def send_discord(names):
    webhook = os.environ.get("DISCORD_WEBHOOK_URL", "").strip()

    if not webhook:
        print("ERREUR : secret absent ou vide.")
        return

    print("Secret présent :", bool(webhook))
    print("Format URL Discord :", webhook.startswith("https://discord.com/api/webhooks/"))

    message = "**Nouveaux pseudos candidats (disponibilité non vérifiée) :**\n"
    message += "\n".join(f"`{name}`" for name in names)

    data = json.dumps({"content": message}).encode("utf-8")
    request = urllib.request.Request(
        webhook,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            print("Discord :", response.status)
    except urllib.error.HTTPError as error:
        print("Erreur Discord :", error.code)
        print(error.read().decode("utf-8", errors="replace"))
        raise

if __name__ == "__main__":
    names = generate_candidates(15)

    with open("pseudos_discord.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(names) + "\n")

    send_discord(names)
