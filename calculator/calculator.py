while True:
    print("""
   1.Addition
   2.Subtraction
   3.Multiplication
   4.Exit
   """)

    choice = input("Enter your choice: ")

    if choice == "1":
        num1 = int(input("Enter Number 1: "))
        num2 = int(input("Enter Number 2: "))
        print("Addition is", num1 + num2)

    elif choice == "2":
        num1 = int(input("Enter Number 1: "))
        num2 = int(input("Enter Number 2: "))
        print("Subtraction is", num1 - num2)

    elif choice == "3":
        num1 = int(input("Enter Number 1: "))
        num2 = int(input("Enter Number 2: "))
        print("Multiplication is", num1 * num2)

    elif choice == "4":
        print("Exiting... Bye!")
        break

    else:
        print("Invalid choice, try again!")
    