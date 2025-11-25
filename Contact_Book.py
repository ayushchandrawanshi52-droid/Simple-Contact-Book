# Simple Contact Book (Beginner Version)

while True:
    print("\n1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Name: ")
        phone = input("Phone: ")
        email = input("Email: ")

        file = open("contacts.txt", "a")
        file.write(name + "," + phone + "," + email + "\n")
        file.close()

        print("Contact Saved!")

    elif choice == "2":
        print("\n--- Contact List ---")
        try:
            file = open("contacts.txt", "r")
            for line in file:
                n, p, e = line.strip().split(",")
                print("Name:", n, " Phone:", p, " Email:", e)
            file.close()
        except:
            print("No contacts found!")

    elif choice == "3":
        search = input("Enter name to search: ").lower()
        found = False

        try:
            file = open("contacts.txt", "r")
            for line in file:
                n, p, e = line.strip().split(",")
                if n.lower() == search:
                    print("Found ->", n, p, e)
                    found = True
            file.close()
        except:
            print("No contacts file!")

        if not found:
            print("Contact Not Found!")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
