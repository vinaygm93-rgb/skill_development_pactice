def get_number(message):

    while True:
        value = input(message)

        try:
            return float(value)
        
        except ValueError:
            print("Please enter a valid number.")

def calculator(a, operator,b):

    if operator == '+':
        return a+b   

    elif operator == "-":
        return a-b  

    elif operator == "*":
        return a*b

    elif operator == "/":

        if b == 0:
            raise ZeroDivisionError(
                "Connot divide by zero."
            )       
        return a/b

    elif operator == "//" :
        return a//b

    elif operator == "%":

     if b == 0:
        raise ZeroDivisionError(
            "canoot divide  by zero"
        )
     return a % b

    elif operator == "**":
        return a**b

    else:
        raise ValueError(
            "Unsupported operator."
        )


print("=" * 55)
print("           CALCULATOR")
print("=" * 55)


while True:
    try: 


        first = get_number("First number:")

        operator = input(
            "Operator(+ - / // % **): "
        )


        second = get_number("second number: " )

        result = calculator(
            first,
            operator,
            second
        )

        print(f"Result : {result}")

    except ZeroDivisionError as error:
        print(f"math error:{error}")

    except ValueError as error:
        print(f"Input error:{error}")

    again = input(
            "\nCalculate again? (y/n):"
        )        

    if again != "y":
            break