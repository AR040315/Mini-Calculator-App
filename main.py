print("====================================")
print("      Mini CALCULATOR APP     ")
print("====================================")

while True:
    print("\nChoose Operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Percentage")
    print("6. Simple Interest")
    print("7. Exit")

    choice = input("\nEnter your choice (1-7): ")

    if choice == "1":
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print("Result =", a + b)

    elif choice == "2":
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print("Result =", a - b)

    elif choice == "3":
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print("Result =", a * b)

    elif choice == "4":
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if b == 0:
            print("❌ Cannot divide by zero")
        else:
            print("Result =", a / b)

    elif choice == "5":
        num = float(input("Enter number: "))
        per = float(input("Enter percentage: "))
        print("Result =", (num * per) / 100)

    elif choice == "6":
        p = float(input("Enter Principal: "))
        r = float(input("Enter Rate: "))
        t = float(input("Enter Time (years): "))

        si = (p * r * t) / 100
        total = p + si

        print("Simple Interest =", si)
        print("Total Amount =", total)

    elif choice == "7":
        print("\nThank you for using Mini Calculator 😊")
        break

    else:
        print("❌ Invalid choice, try again")
