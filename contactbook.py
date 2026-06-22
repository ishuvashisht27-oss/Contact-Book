def add_contact():
    name = input("Enter the name: ")
    phone = input("Enter phone: ")

    with open("contact.txt", "a") as file:
        file.write(f"{name},{phone}\n")


def view():
    try:
        with open("contact.txt", "r") as file:
            data = file.read()

            if data:
                print(data)
            else:
                print("No contacts found!")

    except FileNotFoundError:
        print("Contact file not found!")
        

def search():
    search_name = input("Enter name to search: ")
    found = False

    try:
        with open("contact.txt", "r") as file:
            for line in file:
                if search_name.lower() in line.lower():
                    print("Data Found!")
                    print(line)
                    found = True

        if not found:
            print("Contact not found")

    except FileNotFoundError:
        print("File not found!")


while True:

    print("\n--- Contact Book ---")
    print("1. Add")
    print("2. View")
    print("3. Search")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        view()

    elif choice == "3":
        search()

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")