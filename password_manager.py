import json
import os

FILE_NAME = "passwords.json"

# Load saved passwords
def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}

# Save passwords
def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

# Add new account
def add_password(data):
    website = input("Enter website: ")
    username = input("Enter username/email: ")
    password = input("Enter password: ")

    data[website] = {
        "username": username,
        "password": password
    }

    save_data(data)
    print("✅ Password saved successfully!\n")

# View all accounts
def view_passwords(data):
    if not data:
        print("No saved accounts.\n")
        return

    print("\nSaved Accounts:")
    for website, details in data.items():
        print(f"Website: {website}")
        print(f"Username: {details['username']}")
        print(f"Password: {details['password']}")
        print("-" * 30)

# Search for an account
def search_password(data):
    website = input("Enter website to search: ")
    if website in data:
        print("\nAccount Found!")
        print(f"Username: {data[website]['username']}")
        print(f"Password: {data[website]['password']}\n")
    else:
        print("❌ Account not found.\n")

# Delete an account
def delete_password(data):
    website = input("Enter website to delete: ")
    if website in data:
        del data[website]
        save_data(data)
        print("🗑️ Account deleted successfully!\n")
    else:
        print("❌ Account not found.\n")

# Main menu
def main():
    data = load_data()

    while True:
        print("==== PASSWORD MANAGER ====")
        print("1. Add Password")
        print("2. View Passwords")
        print("3. Search Password")
        print("4. Delete Password")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_password(data)
        elif choice == "2":
            view_passwords(data)
        elif choice == "3":
            search_password(data)
        elif choice == "4":
            delete_password(data)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()