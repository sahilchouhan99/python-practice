balance = 5000   
pin = "1234"     
attempts = 3     

def print_receipt(transaction_type, amount=0):
    print("\n----- ATM Receipt -----")
    print("   WELCOME TO MY ATM")
    print("Transaction:", transaction_type)

    if amount > 0:
        print("Amount: ₹", amount)
    print("Available Balance: ₹", balance)
    print("Thank you for banking with us!")
    print("------------------------------\n")

while attempts > 0:
    entered_pin = input("Enter your 4-digit PIN: ")

    if entered_pin == pin:
        print("PIN accepted! Welcome to Python ATM.")

        for i in range(3):
            print("\nATM Menu")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")

            choice = int(input("Enter your choice (1-4): "))

            if choice == 1:
                print("Your balance is: ₹", balance)
                print_receipt("Balance Check")

            elif choice == 2:
                amount = int(input("Enter amount to deposit: "))
                if amount > 0:
                    balance += amount
                    print("₹", amount, "deposited successfully.")
                    print_receipt("Deposit", amount)
                else:
                    print("Invalid deposit amount.")

            elif choice == 3:
                amount = int(input("Enter amount to withdraw: "))
                if amount > balance:
                    print("Insufficient balance!")
                elif amount <= 0:
                    print("Invalid withdrawal amount!")
                else:
                    balance -= amount
                    print("₹", amount, "withdrawn successfully.")
                    print_receipt("Withdrawal", amount)
                    exit()

            elif choice == 4:
                print("Please take your card. Thank you for using Python ATM!")
                exit()

            else:
                print("Invalid choice. Please select from 1-4.")

    else:
        attempts -= 1
        print("Incorrect PIN! Attempts left:", attempts)

        if attempts == 0:
            print("Card blocked due to too many wrong attempts!")
            break