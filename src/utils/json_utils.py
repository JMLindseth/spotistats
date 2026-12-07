import json


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'w') as file:
        file.write(json.dumps(data, indent=2, ensure_ascii=False))
