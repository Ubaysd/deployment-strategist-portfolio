import sys
sys.path.append("agent")
from agent import repondre, INSTRUCTIONS


def call_api(prompt, options, context):
    messages = [
        {"role": "system", "content": INSTRUCTIONS},
        {"role": "user", "content": prompt},
    ]
    return {"output": repondre(messages)}


if __name__ == "__main__":
    print(call_api("On m'a volé mon vélo, quel délai pour déclarer ?", {}, {}))