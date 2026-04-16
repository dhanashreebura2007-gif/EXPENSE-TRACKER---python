def add_expense():
    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Invalid amount!\n")
            return

        category = input("Enter category (Food/Travel/etc): ")
        date = input("Enter date (DD-MM-YYYY): ")
        desc = input("Enter description: ")

        file = open("expense.txt", "a")
        file.write(f"{amount},{category},{date},{desc}\n")
        file.close()

        print("--- Expense Added Successfully! ---")

    except ValueError:
        print("Invalid input! Please enter numeric value.\n")




def view_expense():
    try:
        file = open("expense.txt", "r")
        print("\n===== EXPENSE RECORDS =====")
        count = 0

        for line in file:
            amount, category , date , desc = line.strip().split(",")
            count += 1
            print(f"{count}. Amount: ₹{amount} | Category: {category} | Date: {date} | Description: {desc}")

        if count == 0:
            print("No Expense Found")

        file.close()

    except FileNotFoundError:
        print("No Record Found\n")



def total_expense():
    try:
        file = open("expense.txt", "r")
        total = 0

        for line in file:
            amount, category, date, desc = line.strip().split(",")
            total += float(amount)

        print(f"\n💰 Total Expense: ₹{total}\n")

        file.close()

    except FileNotFoundError:
        print("No Record Found\n")



def filter_by_category():
    user_category = input("Enter category to filter: ").lower()

    try:
        file = open("expense.txt", "r")

        print("\n----- FILTERED RESULTS -----")
        found = 0

        for line in file:
            amount, category, date, desc = line.strip().split(",")

            if category.lower() == user_category:
                print(f"Amount: ₹{amount} | Category: {category} | Date: {date} | Description: {desc}")
                found = 1

        if not found:
            print("No expenses found for this category!")

        file.close()

    except FileNotFoundError:
        print("No records found!\n")



def monthly_expense_report():
    user_month = input("Enter month-year (MM-YYYY): ")

    try:
        file = open("expense.txt", "r")
        total = 0

        print("\n===== MONTHLY REPORT =====")

        for line in file:
            amount, category, date, desc = line.strip().split(",")

            
            month_year = date[3:]

            if month_year == user_month:
                print(f"Amount: ₹{amount} | Category: {category} | Date: {date} | Description: {desc}")
                total += float(amount)

        print(f"\n📊 Total expense for {user_month} = ₹{total}\n")

        file.close()

    except FileNotFoundError:
        print("No records found!\n")



def count_records():
    try:
        file = open("expense.txt", "r")
        count = 0

        for line in file:
            count += 1

        print(f"\n📄 Total number of records: {count}\n")

        file.close()

    except FileNotFoundError:
        print("No Record Found\n")




def main():
    while True:
        print("\n===== Welcome to Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expense")
        print("3. Total Expense")
        print("4. Filter by Category")
        print("5. Monthly Expense Report")
        print("6. Count Records")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expense()
        elif choice == "3":
            total_expense()
        elif choice == "4":
            filter_by_category()
        elif choice == "5":
            monthly_expense_report()
        elif choice == "6":
            count_records()
        elif choice == "7":
            print("\nThank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice!")
            

main()