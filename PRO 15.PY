balance = 5000

while True:
    print("\n1. Check Balance  2. Deposit  3. Withdraw  4. Exit")
    choice = input("Choose option (1-4): ")

    if choice == "1":
        print(f"Current Balance: Rs.{balance}")
    elif choice == "2":
        try:
            amt = float(input("Enter deposit amount: "))
            balance += amt
            print(f"Deposited! New Balance: Rs.{balance}")
        except ValueError:
            print("Invalid input! Please enter numbers only.")
    elif choice == "3":
        try:
            amt = float(input("Enter withdraw amount: "))
            if amt > balance:
                print("Insufficient balance!")
            else:
                balance -= amt
                print(f"Withdrawn! Remaining Balance: Rs.{balance}")
        except ValueError:
            print("Invalid input! Please enter numbers only.")
    elif choice == "4":
        print("Thank you! Goodbye.")
        break
    else:
        print("Invalid choice. Pick 1 to 4.")
