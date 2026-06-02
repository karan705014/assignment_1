print("===== SIMPLE ATM SIMULATOR =====")

correct_pin = "1234"
balance = 10000

entered_pin = input("Enter your ATM PIN: ")

if entered_pin == correct_pin:

    while True:

        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            print("Current Balance:", balance)

        elif choice == "2":

            deposit = float(input("Enter deposit amount: "))

            balance += deposit

            print("Amount Deposited Successfully")
            print("Updated Balance:", balance)

        elif choice == "3":

            withdraw = float(input("Enter withdrawal amount: "))

            if withdraw <= balance:

                balance -= withdraw

                print("Please collect your cash")
                print("Remaining Balance:", balance)

            else:
                print("Insufficient Balance")

        elif choice == "4":

            print("Thank you for using ATM")
            break

        else:
            print("Invalid Choice")

else:
    print("Incorrect PIN")
