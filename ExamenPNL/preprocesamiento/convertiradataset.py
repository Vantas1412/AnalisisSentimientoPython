import json

with open("chat.json", "r", encoding="utf-8") as f:
    data = json.load(f)

messages = data["messages"]
