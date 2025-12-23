import json
import os
import re

FILE_NAME = "contacts.json"

# ---------- Utilities ----------

def normalize_name(name):
    return name.strip().lower()

def is_valid_phone(phone):
    return phone.isdigit() and 7 <= len(phone) <= 15

def is_valid_email(email):
    if not email:
        return True
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email)

def get_non_empty_input(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty.")

# ---------- File Handling ----------

def load_contacts():
    if not os.path.exists(FILE_NAME):
        return {}
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_contacts(contacts):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(contacts, f, indent=4)

# ---------- Core Features ----------

def add_contact(contacts):
    print("\n--- Add Contact ---")

    name = get_non_empty_input("Name: ")
    key = normalize_name(name)

    if key in contacts:
        print("❌ Contact already exists.")
        return

    phone = get_non_empty_input("Phone: ")
    if not is_valid_phone(phone):
        print("❌ Invalid phone number.")
        return

    email = input("Email (optional): ").strip()
    if not is_valid_email(email):
        print("❌ Invalid email format.")
        return

    address = input("Address (optional): ").strip()

    contacts[key] = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    save_contacts(contacts)
    print("✅ Contact added successfully!")

def search_contact(contacts):
    print("\n--- Search Contact ---")
    if not contacts:
        print("No contacts available.")
        return

    query = normalize_name(get_non_empty_input("Enter name or part of name: "))
    results = [c for k, c in contacts.items() if query in k]

    if not results:
        print("No matching contacts found.")
        return

    for contact in results:
        display_contact(contact)

def display_contact(contact):
    print(
        f"\nName: {contact['name']}\n"
        f"Phone: {contact['phone']}\n"
        f"Email: {contact.get('email','')}\n"
        f"Address: {contact.get('address','')}\n"
    )

def display_contacts(contacts):
    print("\n--- All Contacts ---")
    if not contacts:
        print("No contacts found.")
        return

    for key in sorted(contacts.keys()):
        display_contact(contacts[key])

def update_contact(contacts):
    print("\n--- Update Contact ---")
    if not contacts:
        print("No contacts available.")
        return

    name = get_non_empty_input("Enter exact contact name to update: ")
    key = normalize_name(name)

    if key not in contacts:
        print("Contact not found.")
        return

    contact = contacts[key]
    display_contact(contact)

    new_phone = input("New phone (Enter to keep): ").strip()
    if new_phone:
        if not is_valid_phone(new_phone):
            print("❌ Invalid phone. Update cancelled.")
            return
        contact["phone"] = new_phone

    new_email = input("New email (Enter to keep): ").strip()
    if new_email:
        if not is_valid_email(new_email):
            print("❌ Invalid email. Update cancelled.")
            return
        contact["email"] = new_email

    new_address = input("New address (Enter to keep): ").strip()
    if new_address:
        contact["address"] = new_address

    new_name = input("New name (Enter to keep): ").strip()
    if new_name:
        new_key = normalize_name(new_name)
        contact["name"] = new_name
        if new_key != key:
            contacts[new_key] = contact
            del contacts[key]
    else:
        contacts[key] = contact

    save_contacts(contacts)
    print("✅ Contact updated successfully!")

def delete_contact(contacts):
    print("\n--- Delete Contact ---")
    if not contacts:
        print("No contacts available.")
        return

    name = get_non_empty_input("Enter exact contact name to delete: ")
    key = normalize_name(name)

    if key not in contacts:
        print("Contact not found.")
        return

    confirm = input(
        f"Are you sure you want to delete '{contacts[key]['name']}'? (y/n): "
    ).strip().lower()

    if confirm == "y":
        del contacts[key]
        save_contacts(contacts)
        print("✅ Contact deleted.")
    else:
        print("Deletion cancelled.")

# ---------- Menu ----------

def print_menu():
    print("\n====== Contact Management System ======")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Display All Contacts")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

def main():
    contacts = load_contacts()

    while True:
        print_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            search_contact(contacts)
        elif choice == "3":
            display_contacts(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please select between 1 and 6.")

if __name__ == "__main__":
    main()
