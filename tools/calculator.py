def calculator(expression: str):
    try:
        allowed_characters = "0123456789+-*/(). "

        if not expression or not expression.strip():
            raise ValueError("Expression cannot be empty")

        if not all(char in allowed_characters for char in expression):
            raise ValueError("Invalid mathematical expression")

        result = eval(expression, {"__builtins__": {}}, {})

        return {
            "success": True,
            "expression": expression,
            "result": result
        }

    except ZeroDivisionError:
        return {
            "success": False,
            "error": "Division by zero is not allowed"
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }