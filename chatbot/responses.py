import json

with open("data/responses.json", "r") as f:
    RESPONSES = json.load(f)

def get_reply(intent):
    return RESPONSES.get(intent, "Sorry, I don't understand that yet.")
