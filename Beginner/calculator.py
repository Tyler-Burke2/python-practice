print("What kind of math problem are you going to be doing today?")

# MAIN LOOP
while True:
    operator = input("Addition, Subtraction, Multiplication, or Division? ")
    first_num = float(input("What is the first number you will be working with today? "))
    second_num = float(input("What is the second number you will be working with today? "))

    # MATH LOGIC
    if operator == "Addition":
        addition = first_num + second_num
        print(f"{first_num} + {second_num} = {addition}")

    elif operator == "Subtraction":
        subtraction = first_num - second_num
        print (f"{first_num} - {second_num} = {subtraction}")

    elif operator == "Multiplication":
        multiplication = first_num * second_num
        print (f"{first_num} * {second_num} = {multiplication}")
        
    elif operator == "Division":
        if second_num == 0:
            print("Cannot divide by 0!")
        else:
            division = first_num / second_num
            print (f"{first_num} / {second_num} = {division}")

    else:
        print("Invalid operator.")

    print("Would you like to do another equation?")
    repeat = input("(Y/N) ")
    if repeat == "N":
        break