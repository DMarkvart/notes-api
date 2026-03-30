import json
import os

FILE = 'notes.json'


def load()->dict:
    if not os.path.exists(FILE):
        return {}
    with open(FILE, 'r', encoding="utf-8") as f:
        data = json.load(f)
        return {int(k):v for k,v in data.items()}

def save(data:dict)->None:
    with open(FILE, 'w', encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
