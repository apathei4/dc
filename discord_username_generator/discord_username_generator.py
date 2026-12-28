
import os
import random
import urllib.request
import json
from itertools import product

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
    print("ERREUR : le secret est absent ou vide.")
    return

print("Secret présent :", bool(webhook))
print("Début de l'URL correct :", webhook.startswith("https://discord.com/api/webhooks/"))

    message = "**Nouveaux pseudos candidats (disponibilité non vérifiée) :**\n"
    message += "\n".join(f"`{name}`" for name in names)

    data = json.dumps({"content": message}).encode("utf-8")
    request = urllib.request.Request(
        webhook,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(request, timeout=15) as response:
        print("Discord :", response.status)

if __name__ == "__main__":
    names = generate_candidates(15)
    with open("pseudos_discord.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(names) + "\n")
    send_discord(names)
