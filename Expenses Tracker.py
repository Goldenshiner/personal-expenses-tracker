expenseslist = []
print("Welcome to the Expenses Tracker!🙏")
while True:
    print("\nMenu:")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total Expenses")
    print("4. Exit")
    
    choice = input("Choose an option (1-4): ")
    
    if choice == '1':
        date = input("Enter the date: ")
        category = input("Enter the category (e.g., Food, Transport): ")
        amount = float(input("Enter the amount: "))

        expense = {'date': date, 'category': category, 'amount': amount}
        expenseslist.append(expense)
        print("Expense added successfully!")

    elif choice == '2':
        if len(expenseslist) == 0:
            print("No expenses recorded.")
        else:
            print("\nYour all expenses:")
            for expense in expenseslist:
                print(f"Date: {expense['date']}, Category: {expense['category']}, Amount: {expense['amount']}")

    elif choice == '3':
        total = 0
        for expense in expenseslist:
            total += expense['amount']   

        print(f"Total Expenses: {total}")   

    elif choice == '4':
        print("Thank you for using our services😊.")
        print("Exiting the Expenses Tracker. Goodbye!")
        break

    else:
        print("Invalid choice. Please select a valid option.")        

                    
        
            