import calculator
def showOptions():
    print("Options:")
    print("1 - Add")
    print("2 - Subtract")
    print("3 - Multiply")
    print("4 - Divide")
    print("0 - Exit")
def askChoice():
    choice = int(input("Your choice: "))
    return choice
def askValue():
    number1 = float(input("Insert first addend value: "))
    number2 = float(input("Insert second addend value: "))
    return number1, number2
def main():
    print("Program starting.")
    while True:
        showOptions()
        yourchoice = askChoice()
        if yourchoice == 0:
            print("Exiting program.")
            break
        elif yourchoice in [1, 2, 3, 4]:
            values = askValue()
            if yourchoice == 1:
                result=calculator.add(*values)
                print(f"{values[0]}+{values[1]}={result}")
                print(f"{values}=c")
            elif yourchoice == 2:
                result=calculator.subtract(*values)
                print(f"{values[0]}-{values[1]}={result}")
            elif yourchoice == 3:
                result=calculator.multiply(*values)
                print(f"{values[0]}*{values[1]}={result}")
            elif yourchoice == 4:
                result=calculator.divide(*values)
                print(f"{values[0]}/{values[1]}={result}")
        else:
            print("Invalid choice.")
        print()
    print("\nProgram ending.")
main()
