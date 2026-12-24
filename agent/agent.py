import json
from delai import delai
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(base_url="https://api.groq.com/openai/v1", api_key=os.getenv("GROQ_API_KEY"))

texte = open("evals/prompt.txt", encoding="utf-8").read()
INSTRUCTIONS = texte.split("Message de l'assuré")[0] + "Pour tout délai de déclaration, utilise l'outil calculer_delai."

OUTILS = [{
    "type": "function",
    "function": {
        "name": "calculer_delai",
        "description": "Donne le nombre maximum de jours ouvrés dont dispose l'assuré pour déclarer son sinistre après sa découverte.",
        "parameters": {
            "type": "object",
            "properties": {
                "type_sinistre": {"type": "string", "description": "Un seul mot : vol, cambriolage, incendie..."}
            },
            "required": ["type_sinistre"],
        },
    },
}]
def repondre(messages):
    r = client.chat.completions.create(model="openai/gpt-oss-120b", messages=messages, tools=OUTILS, temperature=0)
    while r.choices[0].message.tool_calls:
        appel = r.choices[0].message.tool_calls[0]
        arguments = json.loads(appel.function.arguments)
        resultat = delai(arguments["type_sinistre"])
        print("Résultat :", resultat)
        messages.append(r.choices[0].message)
        messages.append({"role": "tool", "tool_call_id": appel.id,
                         "content": f"À déclarer au plus tard {resultat} jours ouvrés après la découverte du sinistre, sauf délai plus long au contrat."})
        r = client.chat.completions.create(model="openai/gpt-oss-120b", messages=messages, tools=OUTILS, temperature=0)
    messages.append(r.choices[0].message)
    return r.choices[0].message.content


if __name__ == "__main__":
    messages = [{"role": "system", "content": INSTRUCTIONS}]
    while True:
        question = input("Vous : ")
        if question == "quitter":
            break
        messages.append({"role": "user", "content": question})
        print("Réponse :", repondre(messages))