def calculator(
    expression: str | None = None,
    operation: str | None = None,
    a: float | int | None = None,
    b: float | int | None = None,
) -> str:
    try:
        if expression is not None:
            result = eval(expression)
            return str(result)

        if operation is not None and a is not None and b is not None:
            if operation == "add":
                return str(a + b)
            if operation == "subtract":
                return str(a - b)
            if operation == "multiply":
                return str(a * b)
            if operation == "divide":
                if b == 0:
                    return "error: division by zero"
                return str(a / b)

            return f"error: unsupported operation '{operation}'"

        return "error: invalid arguments for calculator"

    except Exception as e:
        return f"error: {e}"