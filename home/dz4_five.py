while True:
    num1 = int(input("введите первое чило -> "))
    num2 = int(input("введите второе число  -> "))
    znaki = input("введите что-то из скобочек (+, -, *, /)  -> ")

    if (znaki == "+"):
        print(num1 + num2) 
    elif (znaki == "-"):
        print(num1 - num2) 
    elif (znaki == "*"):
        print(num1 * num2)
    elif (znaki == "/"):
        print(num1 / num2)  
    else:
        print("error")