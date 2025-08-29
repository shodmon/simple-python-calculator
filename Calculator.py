# Beginner Calculator

enter = int(input ("What mathematic operation would you like to do?"
"\n1. Addition"
"\n2. Subtraction"
"\n3. Multiplication"
"\n4. Division"
"\n"
))

requestNumberA = "Please type first number: "
requestNumberB = "Please type second number: "

if enter == 1:
    a = int(input(requestNumberA))
    b = int(input(requestNumberB))
    c = a + b
    print("Final result is", c)

elif enter == 2:
    a = int(input(requestNumberA))
    b = int(input(requestNumberB))
    c = a - b
    print("Final result is", c)

elif enter == 3:
    a = int(input(requestNumberA))
    b = int(input(requestNumberB))
    c = a * b
    print("Final result is", c)

elif enter == 4:
    a = int(input(requestNumberA))
    b = int(input(requestNumberB))
    c = a / b
    print("Final result is", c)
    
print("Thank you for using the calculator")

# Made by Shodmon Babakhanzoda, 2025