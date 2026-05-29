# contacts_manager.py

import json
import re
import csv
from datetime import datetime

FILE_NAME = "contacts_data.json"


# =========================
# VALIDATION FUNCTIONS
# =========================

def validate_phone(phone):
    """Validate phone number"""
    digits = re.sub(r"\D", "", phone)

    if 10 <= len(digits) <= 15:
        return True, digits

    return False, None


def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

    return re.match(pattern, email) is not None


# =========================
# FILE FUNCTIONS
# =========================

def load_contacts():
    """Load contacts from JSON file"""

    try:
        with open(FILE_NAME, "r") as file:
            contacts = json.load(file)

        print("✅ Contacts loaded successfully!")
        return contacts

    except FileNotFoundError:
        print("✅ No existing contacts file found.")
        return {}

    except json.JSONDecodeError:
        print("❌ Error reading contacts file.")
        return {}


def save_contacts(contacts):
    """Save contacts to JSON file"""

    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

    print("✅ Contacts saved successfully!")


# =========================
# ADD CONTACT
# =========================

def add_contact(contacts):

    print("\n--- ADD CONTACT ---")

    name = input("Enter name: ").strip()

    if not name:
        print("❌ Name cannot be empty.")
        return

    if name in contacts:
        print("❌ Contact already exists.")
        return

    # Phone validation
    while True:
        phone = input("Enter phone number: ").strip()

        valid, clean_phone = validate_phone(phone)

        if valid:
            break

        print("❌ Invalid phone number.")

    # Email validation
    while True:
        email = input("Enter email: ").strip()

        if email == "" or validate_email(email):
            break

        print("❌ Invalid email format.")

    address = input("Enter address: ").strip()

    group = input(
        "Enter group (Friends/Work/Family/Other): "
    ).strip()

    if not group:
        group = "Other"

    contacts[name] = {
        "phone": clean_phone,
        "email": email,
        "address": address,
        "group": group,
        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat()
    }

    save_contacts(contacts)

    print(f"✅ Contact '{name}' added successfully!")


# =========================
# SEARCH CONTACT
# =========================

def search_contact(contacts):

    print("\n--- SEARCH CONTACT ---")

    search = input("Enter name to search: ").lower().strip()

    found = False

    for name, info in contacts.items():

        if search in name.lower():

            found = True

            print("\n----------------------------")
            print(f"👤 Name: {name}")
            print(f"📞 Phone: {info['phone']}")
            print(f"📧 Email: {info['email']}")
            print(f"📍 Address: {info['address']}")
            print(f"👥 Group: {info['group']}")

    if not found:
        print("❌ No contact found.")


# =========================
# UPDATE CONTACT
# =========================

def update_contact(contacts):

    print("\n--- UPDATE CONTACT ---")

    name = input("Enter contact name to update: ").strip()

    if name not in contacts:
        print("❌ Contact not found.")
        return

    print("Leave field empty to keep old value.")

    new_phone = input("Enter new phone: ").strip()

    if new_phone:

        valid, clean_phone = validate_phone(new_phone)

        if valid:
            contacts[name]["phone"] = clean_phone
        else:
            print("❌ Invalid phone number.")

    new_email = input("Enter new email: ").strip()

    if new_email:

        if validate_email(new_email):
            contacts[name]["email"] = new_email
        else:
            print("❌ Invalid email.")

    new_address = input("Enter new address: ").strip()

    if new_address:
        contacts[name]["address"] = new_address

    new_group = input("Enter new group: ").strip()

    if new_group:
        contacts[name]["group"] = new_group

    contacts[name]["updated_at"] = datetime.now().isoformat()

    save_contacts(contacts)

    print("✅ Contact updated successfully!")


# =========================
# DELETE CONTACT
# =========================

def delete_contact(contacts):

    print("\n--- DELETE CONTACT ---")

    name = input("Enter contact name to delete: ").strip()

    if name not in contacts:
        print("❌ Contact not found.")
        return

    confirm = input(
        f"Are you sure you want to delete '{name}'? (y/n): "
    ).lower()

    if confirm == "y":

        del contacts[name]

        save_contacts(contacts)

        print("✅ Contact deleted successfully!")

    else:
        print("❌ Delete cancelled.")


# =========================
# DISPLAY ALL CONTACTS
# =========================

def display_all_contacts(contacts):

    print("\n--- ALL CONTACTS ---")

    if not contacts:
        print("No contacts available.")
        return

    for name, info in contacts.items():

        print("\n================================")
        print(f"👤 Name: {name}")
        print(f"📞 Phone: {info['phone']}")
        print(f"📧 Email: {info['email']}")
        print(f"📍 Address: {info['address']}")
        print(f"👥 Group: {info['group']}")


# =========================
# EXPORT TO CSV
# =========================

def export_to_csv(contacts):

    with open("contacts_export.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(
            ["Name", "Phone", "Email", "Address", "Group"]
        )

        for name, info in contacts.items():

            writer.writerow([
                name,
                info["phone"],
                info["email"],
                info["address"],
                info["group"]
            ])

    print("✅ Contacts exported to CSV.")


# =========================
# CONTACT STATISTICS
# =========================

def show_statistics(contacts):

    print("\n--- CONTACT STATISTICS ---")

    total = len(contacts)

    print(f"Total Contacts: {total}")

    groups = {}

    for info in contacts.values():

        group = info["group"]

        groups[group] = groups.get(group, 0) + 1

    print("\nContacts by Group:")

    for group, count in groups.items():
        print(f"{group}: {count}")


# =========================
# MAIN MENU
# =========================

def main():

    contacts = load_contacts()

    while True:

        print("\n====================================")
        print("     CONTACT MANAGEMENT SYSTEM")
        print("====================================")

        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. View All Contacts")
        print("6. Export to CSV")
        print("7. View Statistics")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            search_contact(contacts)

        elif choice == "3":
            update_contact(contacts)

        elif choice == "4":
            delete_contact(contacts)

        elif choice == "5":
            display_all_contacts(contacts)

        elif choice == "6":
            export_to_csv(contacts)

        elif choice == "7":
            show_statistics(contacts)

        elif choice == "8":

            save_contacts(contacts)

            print("\n✅ Thank you for using Contact Manager!")
            break

        else:
            print("❌ Invalid choice. Try again.")


# =========================
# START PROGRAM
# =========================

if __name__ == "__main__":
    main()
