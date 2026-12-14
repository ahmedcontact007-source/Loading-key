
import json
from pathlib import Path
from openai import OpenAI
from cle import charger_cle_gemini

# =====================================
# 1. Définir le fichier JSON
# =====================================

fichier_historique = Path("historique.json")


# =====================================
# 2. Charger l'historique existant
# =====================================

if fichier_historique.exists():
    with open(fichier_historique, "r", encoding="utf-8") as fichier:
        historique = json.load(fichier)
else:
    historique = []


# =====================================
# 3. Connexion à OpenRouter
# =====================================

client1 = OpenAI(
    api_key=charger_cle_gemini("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


# =====================================
# 4. Poser une question
# =====================================

question = input("Vous : ")

# Ajouter la question à l'historique
historique.append({
    "role": "user",
    "content": question
})


# =====================================
# 5. Envoyer l'historique au modèle
# =====================================

response = client1.chat.completions.create(
    model="openrouter/free",
    messages=historique,
    temperature=0.1
)

reponse_ia = response.choices[0].message.content

print("\nAssistant :", reponse_ia)


# =====================================
# 6. Ajouter la réponse à l'historique
# =====================================

historique.append({
    "role": "assistant",
    "content": reponse_ia
})


# =====================================
# 7. Enregistrer dans le fichier JSON
# =====================================

with open(fichier_historique, "w", encoding="utf-8") as fichier:
    json.dump(historique, fichier, ensure_ascii=False, indent=4)


print("\nHistorique enregistré avec succès !")
