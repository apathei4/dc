# Discord Username Generator (gratuit)

## Ce que fait le programme
- Génère de 1 à 10 000 idées de pseudos.
- Propose trois styles : mots, courts/aléatoires et mixte.
- Permet de régler la longueur et d'ajouter parfois des chiffres.
- Évite les doublons et filtre les formats manifestement invalides.
- Enregistre la liste dans `pseudos_discord.txt`.

## Ce qu'il ne fait pas
Il ne vérifie pas automatiquement si un pseudo est libre. Discord ne fournit pas d'API publique officielle pour vérifier en masse la disponibilité des noms. Le programme ne contourne pas les protections de Discord.

## Installation / lancement sous Windows
1. Installe Python 3 depuis https://www.python.org/downloads/ (coche « Add Python to PATH »).
2. Décompresse l'archive ZIP.
3. Double-clique sur `lancer.bat`, ou ouvre un terminal dans le dossier et lance :
   `python discord_username_generator.py`

Aucune bibliothèque externe ni aucun compte API n'est nécessaire.
