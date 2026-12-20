def main():
    expression = input("Expression:").strip()

    x, op, y = expression.split()

    a = float(x)
    b = float(y)

    if op == "+":
        result = a + b

    elif op == "-":
        result = a - b

    elif op == "*":
        result = a * b

    elif op == "/":
        if b == 0:
            print("Can't Divide:")
            return
        else:
            result = a / b

    else:
        return

    print(f"{result:.1f}")


if __name__ == "__main__":
    main()
