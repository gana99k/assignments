num1 = float(input("Enter the dividend: "))
num2 = float(input("Enter the divisor: "))
if num2 == 0:
    print("Error: Divison by zero is not allowed.")
else:
    div_result = num1 / num2
    print(f"Divison: {num1} / {num2} = {div_result}")
