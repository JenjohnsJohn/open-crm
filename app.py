import json
import os
from pathlib import Path
import shlex
import sys
import tempfile


def save(path, data):
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False, encoding="utf-8") as file:
        json.dump(data, file, allow_nan=False)
    os.replace(file.name, path)


def run(folder, command):
    path = folder / STATE
    backup = folder / (STATE + ".backup")
    if command == "restore":
        data = json.loads(backup.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("invalid backup")
        save(path, data)
        return data
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    if command == "backup":
        save(backup, data)
        return "backup saved"
    if command == "show":
        return data
    args = shlex.split(command)
    if not args:
        raise ValueError("missing command")
    output = handle(data, *args)
    save(path, data)
    return output


STATE = "open-crm.json"
HELP = "add ID | note ID \"text\" | stage ID contacted|closed | followup"

def handle(data, action, *args):
    if action == "followup":
        return sorted(k for k,v in data.items() if v["stage"]=="contacted")
    if not args:
        raise ValueError("missing lead")
    key = args[0]
    if action == "add":
        data.setdefault(key,{"stage":"new","notes":[]})
    elif action == "note":
        data[key]["notes"].append(args[1])
    elif action == "stage" and args[1] in {"contacted","closed"}:
        data[key]["stage"] = args[1]
    else:
        raise ValueError("invalid action")
    return data[key]


if __name__ == "__main__":
    print(HELP)
    print("show | backup | restore | quit")
    for line in sys.stdin:
        if line.strip() == "quit":
            break
        try:
            print(json.dumps(run(Path.cwd(), line.strip()), ensure_ascii=True))
        except (ValueError, KeyError, TypeError, OSError, IndexError, OverflowError) as error:
            print("Check input or local data:", type(error).__name__)
