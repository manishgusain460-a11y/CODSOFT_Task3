contacts = []

def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")
    address = input("Enter Address: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(contact)
    print("Contact Added Successfully!")


def view_contacts():
    if not contacts:
        print("No Contacts Found!")
        return

    print("\nCONTACT LIST")
    print("-" * 50)

    for contact in contacts:
        print(f"Name: {contact['name']}")
        print(f"Phone: {contact['phone']}")
        print("-" * 50)


def search_contact():
    search = input("Enter Name or Phone Number: ")

    for contact in contacts:
        if contact["name"].lower() == search.lower() or contact["phone"] == search:
            print("\nContact Found")
            print(contact)
            return

    print("Contact Not Found!")


def update_contact():
    name = input("Enter Contact Name to Update: ")

    for contact in contacts:
        if contact["name"].lower() == name.lower():

            contact["phone"] = input("Enter New Phone Number: ")
            contact["email"] = input("Enter New Email: ")
            contact["address"] = input("Enter New Address: ")

            print("Contact Updated Successfully!")
            return

    print("Contact Not Found!")


def delete_contact():
    name = input("Enter Contact Name to Delete: ")

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            contacts.remove(contact)
            print("Contact Deleted Successfully!")
            return

    print("Contact Not Found!")


while True:

    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        view_contacts()

    elif choice == "3":
        search_contact()

    elif choice == "4":
        update_contact()

    elif choice == "5":
        delete_contact()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")