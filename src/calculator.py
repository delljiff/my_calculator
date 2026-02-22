def add(a, b):
    """Возвращает сумму двух чисел."""
    return a + b


def subtract(a, b):
    """Возвращает разность двух чисел."""
    return a - b


def multiply(a, b):
    """Возвращает произведение двух чисел."""
    return a * b


if __name__ == "__main__":
    num1 = 10
    num2 = 5
    result = add(num1, num2)
    result_sub = subtract(num1, num2)
    result_mul = multiply(num1, num2)
    print(f"Сумма {num1} и {num2} равна {result}")
    print(f"Разность {num1} и {num2} равна {result_sub}")
    print(f"Произведение {num1} и {num2} равно {result_mul}")