a = float(input("Enter First Number : "))
b = float(input("Enter Second Number : "))
op = input("Enter Operator (+,-,*,%,**,/) : ")

if op == '+':
    print(a+b)
elif op == '-':
    print(a-b)
elif op == "*":
    print(a*b)
elif op == "%":
    print(a%b)
elif op == "**":
    print(a**b)
elif op == "/":
    print(a/b)
else:
    print("INVALID")