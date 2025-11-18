import art

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

while True:
    print(art.logo)
    num1 = int(input("What's the first number?: "))
    while True:
        operation = input("+\n-\n*\n/\nPick an operation?: ")
        num2 = int(input("What's the next number?: "))
        result = operations[operation](num1, num2)
        print(f"{float(num1)} {operation} {float(num2)} = {float(result)}")
        choice = input(f"Type 'y' to continue calculating with {float(result)}, or type 'n' to start a new calculation: ")
        if choice == "y":
            num1 = result
        elif choice == "n":
            print("\n" * 40)
            break
