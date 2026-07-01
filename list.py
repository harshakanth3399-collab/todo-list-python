lst = []

def add():
    a = input("Enter the list you want to do: ")
    lst.append(a)
    print("List is added")

def view():
    if len(lst) == 0:
        print("List is empty")
    else:
        for i, item in enumerate(lst, start=1):
            print(f"{i}. {item}")

def remove():
    if len(lst) == 0:
        print("List is empty")
    else:
        for i, item in enumerate(lst, start=1):
            print(f"{i}. {item}")

        try:
            num = int(input("Enter the number you want to remove: "))

            if 1 <= num <= len(lst):
                removed = lst.pop(num - 1)
                print(f"{removed} removed successfully")
            else:
                print("Entered number is invalid")

        except ValueError:
            print("Please enter a valid number")


while True:
    print("1. Add list")
    print("2. View list")
    print("3. Remove list")
    print("4. Exit")

    try:
        choice = int(input("Enter the number: "))

        if choice == 1:
            add()
        elif choice == 2:
            view()
        elif choice == 3:
            remove()
        elif choice == 4:
            print("You are exited")
            break
        else:
            print("Enter number between 1 to 4")

    except ValueError:
        print("Please enter a valid number.")