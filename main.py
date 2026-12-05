import json
import os

FILE_NAME = "contacts.json"

def load_contacts():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

def menu():
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. List Contacts")
    print("3. Search Contact")
    print("4. Edit Contact")
    print("5. Delete Contact")
    print("6. Exit")

contacts = load_contacts()

while True:
    menu()
    choice = input("Enter your choice: ")
    print("DEBUG:", repr(choice))

    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        email = input("Enter email: ")

        contact = {
            "name": name,
            "phone": phone,
            "email": email
        }

        contacts.append(contact)
        save_contacts(contacts)

        print("Contact added successfully!")

    elif choice == "6":
        save_contacts(contacts)
        print("Thank you for using Contact Book!")
        break

    else:
        print("Invalid choice! Please enter 1 or 6.")