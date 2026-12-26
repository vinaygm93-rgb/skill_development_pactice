balance = 5000

while True:

    print("\n1.Check balance")
    print("2.Deposite")
    print("3.Withdraw")
    print("4.Exit")

    choice = input("Choose: ")

    if choice == "1":
        print("Total balance: ",balance)

    elif  choice == "2":
        amount = float(input("Enter  amount: "))

        if amount < 0:
            print("Enter poditive amount.")  
            continue


        balance += amount
        print("Deposit Successful.")

    elif choice == "3":
        amount = float(input("Enter amount: "))    

        if amount <= 0:
            print("Enter positive amount")
        elif amount > balance:
            print("Insufficent balance.")
        else:
            balance -= amount
            print("Withdrawal successful")

    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invlide choice.")