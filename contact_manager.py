"""
Contact Management System - Intermediate Level

Features:
- Store contacts as nested dictionaries: { name: {phone, email, address} }
- Add new contacts (with basic validation)
- Search contacts by partial name
- Update existing contacts
- Delete contacts
- Display all contacts
- Data is saved to a JSON file (contacts.json) so it persists between runs
"""

import json
import os

DATA_FILE = "contacts.json"


# ---------- Data Handling Functions ----------

def load_contacts():
    """Load contacts from JSON file if it exists; otherwise return empty dict."""
    if not os.path.exists(DATA_FILE):
        return {}

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            # Ensure keys are lowercase internally
            return {name.lower(): info for name, info in data.items()}
    except (json.JSONDecodeError, IOError):
        print("Warning: Could not read contacts file properly. Starting fresh.")
        return {}


def save_contacts(contacts):
    """Save contacts dictionary to JSON file."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(contacts, f, indent=4)
    except IOError:
        print("Error: Could not save contacts to file.")


# ---------- Utility / Validation Functions ----------

def normalize_name(name: str) -> str:
    return name.strip().lower()


def is_valid_phone(phone: str) -> bool:
    # Simple validation: phone must be digits and at least 7 characters
    return phone.isdigit() and len(phone) >= 7


def get_non_empty_input(prompt: str) -> str:
    """Keep asking until the user types something non-empty."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Try again.")


# ---------- Core Contact Operations ----------

def add_contact(contacts):
    print("\n--- Add New Contact ---")
    name = get_non_empty_input("Enter name: ")
    key = normalize_name(name)

    if key in contacts:
        print("A contact with this name already exists.")
        return

    phone = get_non_empty_input("Enter phone number: ")
    if not is_valid_phone(phone):
        print("Invalid phone number. Must be digits and at least 7 characters.")
        return

    email = input("Enter email (optional): ").strip()
    address = input("Enter address (optional): ").strip()

    contacts[key] = {
        "name": name.strip(),      # store original capitalization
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

    query = input("Enter name or part of name to search: ").strip().lower()
    if not query:
        print("Search query cannot be empty.")
        return

    results = [
        info for key, info in contacts.items()
        if query in key
    ]

    if not results:
        print("No matching contacts found.")
        return

    print(f"\nFound {len(results)} contact(s):")
    for idx, c in enumerate(results, start=1):
        print(f"{idx}. {c['name']} | Phone: {c['phone']} | "
              f"Email: {c.get('email','')} | Address: {c.get('address','')}")


def display_contacts(contacts):
    print("\n--- All Contacts ---")
    if not contacts:
        print("No contacts to display.")
        return

    # Sort by name
    sorted_contacts = sorted(contacts.values(), key=lambda x: x["name"].lower())

    for idx, c in enumerate(sorted_contacts, start=1):
        print(f"{idx}. {c['name']} | Phone: {c['phone']} | "
              f"Email: {c.get('email','')} | Address: {c.get('address','')}")


def update_contact(contacts):
    print("\n--- Update Contact ---")
    if not contacts:
        print("No contacts available.")
        return

    name = get_non_empty_input("Enter the exact name of the contact to update: ")
    key = normalize_name(name)

    if key not in contacts:
        print("Contact not found.")
        return

    contact = contacts[key]
    print(f"Current details:\n"
          f"Name: {contact['name']}\n"
          f"Phone: {contact['phone']}\n"
          f"Email: {contact.get('email','')}\n"
          f"Address: {contact.get('address','')}\n")

    # Ask for new values (press Enter to keep old value)
    new_phone = input("New phone (leave empty to keep current): ").strip()
    new_email = input("New email (leave empty to keep current): ").strip()
    new_address = input("New address (leave empty to keep current): ").strip()

    if new_phone:
        if not is_valid_phone(new_phone):
            print("Invalid phone number. Update cancelled.")
            return
        contact["phone"] = new_phone

    if new_email:
        contact["email"] = new_email

    if new_address:
        contact["address"] = new_address

    # Optional: allow change of name key
    new_name = input("New name (leave empty to keep current): ").strip()
    if new_name:
        new_key = normalize_name(new_name)
        # Move record if key changed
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

    name = get_non_empty_input("Enter the exact name of the contact to delete: ")
    key = normalize_name(name)

    if key not in contacts:
        print("Contact not found.")
        return

    confirm = input(f"Are you sure you want to delete '{contacts[key]['name']}'? (y/n): ").strip().lower()
    if confirm == "y":
        del contacts[key]
        save_contacts(contacts)
        print("✅ Contact deleted.")
    else:
        print("Deletion cancelled.")


# ---------- Menu / Main Loop ----------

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
