import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory

folder = Path(__file__).resolve().parent
data = folder / "contacts.json"


def load():
    if not data.exists():
        return []
    with data.open(encoding="utf-8") as file:
        contacts = json.load(file)
    if not isinstance(contacts, list):
        raise ValueError("Expected a list of contacts.")
    for item in contacts:
        if not isinstance(item, dict) or not all(
            isinstance(item.get(key), str) for key in ("name", "phone", "address")
        ):
            raise ValueError("Invalid contact in contacts.json.")
    return contacts


def save(contacts):
    with TemporaryDirectory(dir=data.parent) as folder:
        temp = Path(folder) / data.name
        with temp.open("w", encoding="utf-8") as file:
            json.dump(contacts, file, indent=2, ensure_ascii=False)
            file.write("\n")
        temp.replace(data)


def digits(phone):
    return "".join(x for x in phone if x in "0123456789")


def check(phone):
    if phone.startswith("+"):
        phone = phone[1:]
    return 7 <= len(digits(phone)) <= 15 and all(
        x in "0123456789 ()-" for x in phone
    )


def search(contacts, text):
    num = digits(text)
    name = text.casefold()
    if not all(x in "0123456789 +()-" for x in text):
        num = ""
    matches = []
    for item in contacts:
        if name in item["name"].casefold():
            matches.append(item)
        elif num and num in digits(item["phone"]):
            matches.append(item)
    return matches


def export(contacts):
    with (folder / "contacts.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Phone", "Address"])
        for item in contacts:
            writer.writerow([item["name"], item["phone"], item["address"]])
