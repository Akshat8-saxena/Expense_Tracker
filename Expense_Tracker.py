def add_expense():
    while True:
        name=input("Enter Expense Name:")
        amount=input("Enter Expense Amount:")
        with open ("expenses.txt","a") as file:
            file.write(name + " " + amount + "\n")
            print("Expense added successfully !")
            choice = input("Do You Want To Add Another Expense (yes/no)")
            if choice.lower() != "yes":
                break



def view_expense():
    expense = {}

    try:
        with open("expenses.txt", "r") as file:
            data = file.read()

            for line in data.split("\n"):
                parts = line.split()

                if len(parts) == 2:
                    expense[parts[0]] = float(parts[1])

        print("\nYour Expenses:")

        for name, amount in expense.items():
            print(name, ":", amount)

    except FileNotFoundError:
        print("No Expense Found")
        
def total_expense():
    total = 0
    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                parts = line.split()
                if len(parts) == 2:
                    total += float(parts[1])
        print("Total Expense:", total)
    except FileNotFoundError:
        print("Expense Not Found")
while True :
    print("\n--- EXPENSES TRACKER ---")
    print("1. Add Expense")
    print("2. View Expense ")
    print("3. total Expense")
    print("4. Exit")
    choice = input("Enter Your Choice")
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expense()
    elif choice == "3":
        total_expense()
    elif choice == "4":
        print("Thank You")
        break
    else :
        print("Invalid Choice ")