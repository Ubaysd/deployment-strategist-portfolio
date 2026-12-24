import json
from delai import delai
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(base_url="https://api.groq.com/openai/v1", api_key=os.getenv("GROQ_API_KEY"))

texte = open("evals/prompt.txt", encoding="utf-8").read()
INSTRUCTIONS = texte.split("Message de l'assuré")[0] + "Pour tout délai de déclaration, utilise l'outil calculer_delai."

messages = [
    {"role": "system", "content": INSTRUCTIONS},
]
OUTILS = [{
    "type": "function",
    "function": {
        "name": "calculer_delai",
        "description": "Donne le délai légal minimum de déclaration, en jours ouvrés.",
        "parameters": {
            "type": "object",
            "properties": {
                "type_sinistre": {"type": "string", "description": "Un seul mot : vol, cambriolage, incendie..."}
            },
            "required": ["type_sinistre"],
        },
    },
}]
while True:
    question = input("Vous : ")
    if question == "quitter":
        break
    messages.append({"role": "user", "content": question})

    r = client.chat.completions.create(model="openai/gpt-oss-120b", messages=messages, tools=OUTILS)

    while r.choices[0].message.tool_calls:
        appel = r.choices[0].message.tool_calls[0]
        arguments = json.loads(appel.function.arguments)
        resultat = delai(arguments["type_sinistre"])
        print("Résultat :", resultat)
        messages.append(r.choices[0].message)
        messages.append({"role": "tool", "tool_call_id": appel.id, "content": f"{resultat} jours ouvrés"})
        r = client.chat.completions.create(model="openai/gpt-oss-120b", messages=messages, tools=OUTILS)

    print("Réponse :", r.choices[0].message.content)
    messages.append(r.choices[0].message)