import json

def load_characters(x):
    with open(x) as f:
        characters=json.load(f)
    return characters
