import os

CONTACTS_FILE = "contacts.txt"

def add_contact():
    name = input("Enter contact name: ").strip()
    phone = input("Enter phone number: ").strip()

    if name == "" or phone == "":
        print("Name and phone cannot be empty.")
        return

    try:
        with open(CONTACTS_FILE, "a") as file:
            file.write(f"{name},{phone}\n")
        print("Contact added successfully.")
    except Exception as e:
        print(f"Error writing to file: {e}")

def view_contacts():
    try:
        with open(CONTACTS_FILE, "r") as file:
            contacts = file.readlines()
            if not contacts:
                print("No contacts found.")
                return
            print("\n--- Contact List ---")
            for contact in contacts:
                name, phone = contact.strip().split(",", 1)
                print(f"Name: {name}, Phone: {phone}")
    except FileNotFoundError:
        print("No contacts file found. Add a contact first.")
    except Exception as e:
        print(f"Error reading file: {e}")

def search_contact():
    keyword = input("Enter name or part of name to search: ").strip().lower()
    if not keyword:
        print("Search keyword cannot be empty.")
        return
    try:
        with open(CONTACTS_FILE, "r") as file:
            contacts = file.readlines()
            results = []
            for contact in contacts:
                name, phone = contact.strip().split(",", 1)
                if keyword in name.lower():
                    results.append((name, phone))
            if results:
                print("\n--- Search Results ---")
                for name, phone in results:
                    print(f"Name: {name}, Phone: {phone}")
            else:
                print("No matching contacts found.")
    except FileNotFoundError:
        print("No contacts file found. Add a contact first.")
    except Exception as e:
        print(f"Error searching contacts: {e}")

def show_menu():
    print("\nContact Book CLI")
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Exit")

def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            print("Exiting program.")
            break
        else:
            print("Invalid option. Please choose between 1-4.")

if __name__ == "__main__":
    main()

