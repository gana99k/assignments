a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
big = max(a, b)
while True:
    if big % a == 0 and big % b == 0:
        print("The L.C.M. is =", big)
        break
    big += 1
