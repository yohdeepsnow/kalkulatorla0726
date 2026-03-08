"""
2802398151 - EMMANUEL SILANGGA
2802408190 - JAMES ALEXANDER MOSES KARTOLO
2802399564 - KEIGHTON THEO MINTARYA
2802421160 - LIONEL KHARISMA HIMAWAN
2802403605 - NADYA ROSELANI BRAMANJAYA
2802478455 - RYAN HAZZEL CHANDRA
"""

def main():
    try:
        num1 = float(input("Enter number 1: "))
        num2 = float(input("Enter number 2: "))
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
        return

    op = input("Enter operation (+, -, *, /): ")

    if op == '+':
        result = num1 + num2
        print(f"{num1} + {num2} = {result}")
    elif op == '-':
        result = num1 - num2
        print(f"{num1} - {num2} = {result}")
    elif op == '*':
        result = num1 * num2
        print(f"{num1} * {num2} = {result}")
    elif op == '/':
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
        else:
            result = num1 / num2
            print(f"{num1} / {num2} = {result}")
    else:
        print("Invalid operation symbol. Please use +, -, *, or /.")

if __name__ == "__main__":
    main()
