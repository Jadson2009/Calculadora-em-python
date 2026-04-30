num1 = float(input("enter first number: "))
num2 = float(input("enter second number: "))
op = input("Enter a Operator: ")

if op == "+":
    print(num1 + num2)
elif op == "-":
    print(num1 - num2)
elif op == "*":
    print(num1 * num2)
elif op == "/":
    print(num1 / num2)
else:
    print("Error!")