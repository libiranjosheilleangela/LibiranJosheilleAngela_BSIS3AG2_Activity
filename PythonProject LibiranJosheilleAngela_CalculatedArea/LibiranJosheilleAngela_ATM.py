Acc_ID = "101705"
Acc_Name = "Josheille Libiran"
Acc_Pass = "2005"
Authentication = False
Balance = 10000.00
Attempts = 2

while Attempts > 0:
    input_ID = input("Enter the account ID: ")
    input_Pass = input("Enter the account password: ")

    if input_ID == Acc_ID and input_Pass == Acc_Pass:
        print(f"\nAccess Granted! Welcome, ", Acc_Name)
        Authentication = True
        break
    else:
        Attempts -= 1
        print(f"Invalid Credentials! Attempts remaining: ", Attempts)


if Authentication:
    while True:
        print("")
        print("1 | Account Balance")
        print("2 | Deposit")
        print("3 | Withdraw")
        print("4 | Exit")

        choice = input("Enter your choice: ")
        print("")

        if choice == '1':
            print(f"Current Balance: $", Balance)

        elif choice == '2':
            d_amount = float(input("Enter the amount to deposit: "))
            if d_amount > 0:
                Balance += d_amount
                print(f"Successfully deposited $", d_amount)
            else:
                print("Transaction Failed: Invalid amount.")

        elif choice == '3':
            print(f"Current Balance: $", Balance)
            w_amount = float(input("Withdraw amount: "))
            if 0 < w_amount <= Balance:
                Balance -= w_amount
                print(f"Successfully withdrawn $",w_amount)
            else:
                print("Transaction Failed: Insufficient funds or Invalid amount")

        elif choice == '4':
            print("Thank you!")
            break
        else:
            print("Invalid selection")
else:
    # This only triggers if the 'while' loop finishes without Authentication becoming True
    print("\nInvalid credentials: Account Locked")
    print("Please contact your bank for assistance.")