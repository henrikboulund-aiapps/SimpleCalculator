def add_two_numbers() -> int:
    number1 = int(input("Enter first number: "))
    number2 = int(input("Enter second number: "))

    return number1 + number2

def substract_two_numbers() -> int:
    number1 = int(input("Enter first number: "))
    number2 = int(input("Enter second number: "))

    return number1 - number2

def multiply_two_numbers() -> int:
    number1 = int(input("Enter first number: "))
    number2 = int(input("Enter second number: "))

    return number1 * number2

def divide_two_numbers() -> float:
    number1 = float(input("Enter first number: "))
    number2 = float(input("Enter second number: "))

    return number1 / number2

while True:
    print("===SIMPLE CALCULATOR===")

    print("1) Addition \n 2) Subtraction \n 3) Multiplication \n 4) Division")

    choice: int = int(input("Enter your choice: "))


    match choice:
        case 1:
            result: int = add_two_numbers()
            print("RESULT: ", result)
        case 2:
            result: int = substract_two_numbers()
            print("RESULT: ", result)
        case 3:
            result: int = multiply_two_numbers()
            print("RESULT: ", result)
        case 4:
            result: int = divide_two_numbers()
            print("RESULT: ", result)




