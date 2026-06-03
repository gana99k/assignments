choice = input("Choose (+,-,*,/): ")

n1 = float(input("First number: "))
n2 = float(input("Second number: "))

if choice == "+":
    print("Result =", n1 + n2)

elif choice == "-":
    print("Result =", n1 - n2)

elif choice == "*":
    print("Result =", n1 * n2)

elif choice == "/":
    print("Result =", n1 / n2)

else:
    print("Invalid Choice")
