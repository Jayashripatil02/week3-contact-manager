
# Contact Management System
# Week 3 Project - Functions & Dictionaries

import json
import re
import csv
import os
import shutil
from datetime import datetime

FILE_NAME = "contacts_data.json"
BACKUP_FILE = "contacts_backup.json"

# Main dictionary
contacts = {}


# 1. Validate phone number
def validate_phone(phone):
    digits = re.sub(r"\D", "", phone)

    if 10 <= len(digits) <= 15:
        return True, digits

    return False, None


# 2. Validate email
def validate_email(email):
    if email == "":
        return True

    pattern = r"^[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}$"
    return re.match(pattern, email) is not None


# 3. Save contacts to JSON
def save_to_file():
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(contacts, file, indent=4)

        print("Contacts saved successfully!")

    except OSError as error:
        print("Error saving contacts:", error)


# 4. Load contacts from JSON
def load_from_file():
    global contacts

    try:
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as file:
                contacts = json.load(file)

            if not isinstance(contacts, dict):
                contacts = {}
                print("Invalid contact file. Starting fresh.")

        else:
            contacts = {}

    except (OSError, json.JSONDecodeError) as error:
        contacts = {}
        print("Error loading contacts:", error)


# 5. Add contact
def add_contact():
    print("\n--- ADD NEW CONTACT ---")

    name = input("Enter name: ").strip().title()

    if not name:
        print("Name cannot be empty!")
        return

    if name in contacts:
        print("Contact already exists!")
        return

    while True:
        phone = input("Enter phone number: ").strip()
        valid, cleaned_phone = validate_phone(phone)

        if valid:
            break

        print("Enter a valid phone number (10-15 digits).")

    while True:
        email = input("Enter email (optional): ").strip().lower()

        if validate_email(email):
            break

        print("Invalid email format!")

    address = input("Enter address (optional): ").strip()
    group = input("Enter group (Family/Work/Friends): ").strip().title()

    if not group:
        group = "Other"

    current_time = datetime.now().isoformat()

    contacts[name] = {
        "phone": cleaned_phone,
        "email": email or None,
        "address": address or None,
        "group": group,
        "created_at": current_time,
        "updated_at": current_time
    }

    save_to_file()
    print("Contact added successfully!")


# 6. Search contact
def search_contact():
    print("\n--- SEARCH CONTACT ---")

    search = input("Enter name or phone number: ").strip().lower()

    if not search:
        print("Search value cannot be empty!")
        return

    results = {}

    for name, info in contacts.items():
        if (search in name.lower()
                or search in info["phone"]):
            results[name] = info

    display_contacts(results)


# 7. Display contacts
def display_contacts(data):
    if not data:
        print("No contacts found!")
        return

    print("\n" + "=" * 45)
    print("          CONTACT DETAILS")
    print("=" * 45)

    for name, info in data.items():
        print("\nName:", name)
        print("Phone:", info["phone"])
        print("Email:", info["email"] or "Not provided")
        print("Address:", info["address"] or "Not provided")
        print("Group:", info["group"])
        print("-" * 45)


def display_all():
    print("\n--- ALL CONTACTS ---")
    display_contacts(contacts)


# 8. Update contact
def update_contact():
    print("\n--- UPDATE CONTACT ---")

    name = input("Enter contact name: ").strip().title()

    if name not in contacts:
        print("Contact not found!")
        return

    print("Press Enter to keep the existing value.")

    info = contacts[name]

    phone = input("New phone number: ").strip()

    if phone:
        valid, cleaned_phone = validate_phone(phone)

        if not valid:
            print("Invalid phone number!")
            return

        info["phone"] = cleaned_phone

    email = input("New email: ").strip().lower()

    if email:
        if not validate_email(email):
            print("Invalid email!")
            return

        info["email"] = email

    address = input("New address: ").strip()

    if address:
        info["address"] = address

    group = input("New group: ").strip().title()

    if group:
        info["group"] = group

    info["updated_at"] = datetime.now().isoformat()

    save_to_file()
    print("Contact updated successfully!")


# 9. Delete contact
def delete_contact():
    print("\n--- DELETE CONTACT ---")

    name = input("Enter contact name: ").strip().title()

    if name not in contacts:
        print("Contact not found!")
        return

    print("Contact:", name)
    print("Phone:", contacts[name]["phone"])

    choice = input("Are you sure? (yes/no): ").strip().lower()

    if choice == "yes":
        del contacts[name]
        save_to_file()
        print("Contact deleted successfully!")

    else:
        print("Delete operation cancelled.")


# 10. Create backup
def backup_contacts():
    try:
        save_to_file()

        if os.path.exists(FILE_NAME):
            shutil.copy(FILE_NAME, BACKUP_FILE)
            print("Backup created successfully!")

    except OSError as error:
        print("Backup error:", error)


# 11. Export contacts to CSV
def export_csv():
    try:
        with open("contacts.csv", "w", newline="") as file:
            fields = [
                "Name", "Phone", "Email",
                "Address", "Group"
            ]

            writer = csv.writer(file)
            writer.writerow(fields)

            for name, info in contacts.items():
                writer.writerow([
                    name,
                    info["phone"],
                    info["email"],
                    info["address"],
                    info["group"]
                ])

        print("Contacts exported to CSV successfully!")

    except OSError as error:
        print("Export error:", error)


# 12. Statistics
def show_statistics():
    print("\n--- CONTACT STATISTICS ---")

    print("Total contacts:", len(contacts))

    groups = {}

    for info in contacts.values():
        group = info["group"]
        groups[group] = groups.get(group, 0) + 1

    print("\nGroup-wise contacts:")

    for group, count in groups.items():
        print(group, ":", count)


# 13. Main menu
def main():

    load_from_file()

    while True:

        print("\n" + "=" * 45)
        print("       CONTACT MANAGEMENT SYSTEM")
        print("=" * 45)

        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. Display All Contacts")
        print("6. Backup Contacts")
        print("7. Export Contacts to CSV")
        print("8. Show Statistics")
        print("9. Exit")

        choice = input("\nEnter your choice (1-9): ").strip()

        if choice == "1":
            add_contact()

        elif choice == "2":
            search_contact()

        elif choice == "3":
            update_contact()

        elif choice == "4":
            delete_contact()

        elif choice == "5":
            display_all()

        elif choice == "6":
            backup_contacts()

        elif choice == "7":
            export_csv()

        elif choice == "8":
            show_statistics()

        elif choice == "9":
            save_to_file()
            print("Thank you for using Contact Management System!")
            break

        else:
            print("Invalid choice! Please enter 1 to 9.")


# Program execution
if __name__ == "__main__":
    main()
