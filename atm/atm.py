balance = 5000
pin = 1234
attempts = 0  

while attempts < 3:
    user_pin = int(input("Enter your PIN: "))

    if user_pin == pin:
        print("Your balance is:", balance)

        amount = int(input("Enter amount to withdraw: "))
        if amount <= balance:
            balance -= amount
            print("Congratulations! Withdrawal successful.")
            print("New Balance is:", balance)
        else:
            print("Insufficient balance!")

        break  

    else:
        attempts += 1
        print("Incorrect PIN! Attempts left:", 3 - attempts)

        if attempts == 3:
            print(" ATM BLOCKED! Too many incorrect attempts.")
            break