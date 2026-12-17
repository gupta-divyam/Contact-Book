from contacts import check, export, load, save, search


def show(contacts):
    if not contacts:
        print("No contacts found.")
    for n, item in enumerate(contacts, 1):
        print(f"{n}. {item['name']} | {item['phone']} | {item['address']}")


def details(name="", phone="", address=""):
    if name:
        print("Press Enter to keep a field unchanged.")
    while True:
        name = input(f"Name [{name}]: ").strip() or name
        if name:
            break
        print("Enter a name.")
    while True:
        num = input(f"Phone [{phone}]: ").strip() or phone
        if check(num):
            break
        print("Use 7 to 15 digits, optional leading +, spaces, parentheses or hyphens.")
    address = input(f"Address [{address}]: ").strip() or address
    return {"name": name, "phone": num, "address": address}


def main():
    contacts = load()
    while True:
        contacts.sort(key=lambda item: item["name"].casefold())
        print("\nOffline Contact Book")
        print("1. List   2. Add   3. Search   4. Edit   5. Delete   6. Export CSV   0. Exit")
        choice = input("Choose: ").strip()
        if choice == "0":
            return
        if choice == "1":
            show(contacts)
        elif choice == "2":
            contacts.append(details())
        elif choice == "3":
            text = input("Name or phone: ").strip()
            show(search(contacts, text))
        elif choice in ("4", "5"):
            show(contacts)
            if not contacts:
                continue
            try:
                n = int(input("Contact number: "))
            except ValueError:
                print("Enter a number.")
                continue
            if not 1 <= n <= len(contacts):
                print("Invalid contact number.")
                continue
            item = contacts[n - 1]
            if choice == "4":
                item.update(details(item["name"], item["phone"], item["address"]))
            else:
                answer = input(f"Delete {item['name']}? [y/N] ")
                if answer.strip().lower() != "y":
                    continue
                contacts.pop(n - 1)
        elif choice == "6":
            export(contacts)
            print("Exported to contacts.csv.")
        else:
            print("Invalid choice.")
        if choice in ("2", "4", "5"):
            save(contacts)
            print("Changes saved.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print()
    except (OSError, ValueError) as error:
        print(f"Contact book error: {error}")
