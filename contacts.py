import json
from pathlib import Path

DATA_FILE = Path("contacts.json")


def load_contacts():
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_contacts(contacts):
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(contacts, f, indent=2)


def add_contact(contacts):
    name = input("Enter name: ").strip()
    phone = input("Enter phone: ").strip()
    email = input("Enter email (optional): ").strip()

    if not name or not phone:
        print("Name and phone are required.")
        return

    contacts.append({"name": name, "phone": phone, "email": email})
    save_contacts(contacts)
    print("Contact saved!")


def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return
    print("\n--- Contacts ---")
    for i, c in enumerate(contacts, start=1):
        email_part = f" | {c['email']}" if c.get("email") else ""
        print(f"{i}. {c['name']} - {c['phone']}{email_part}")


def search_contact(contacts):
    query = input("Enter name to search: ").strip().lower()
    matches = [c for c in contacts if query in c["name"].lower()]
    if not matches:
        print("No matching contact found.")
        return
    print("\n--- Search Results ---")
    for c in matches:
        email_part = f" | {c['email']}" if c.get("email") else ""
        print(f"* {c['name']} - {c['phone']}{email_part}")


def delete_contact(contacts):
    view_contacts(contacts)
    if not contacts:
        return
    try:
        idx = int(input("Enter contact number to delete: "))
        if 1 <= idx <= len(contacts):
            removed = contacts.pop(idx - 1)
            save_contacts(contacts)
            print(f"Deleted: {removed['name']}")
        else:
            print("Invalid number.")
    except ValueError:
        print("Invalid input.")


def main():
    contacts = load_contacts()
    while True:
        print("\n=== Contact Book (Python) ===")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Choice: ").strip()
        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
