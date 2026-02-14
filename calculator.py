#!/usr/bin/env python3
"""Базовый консольный калькулятор."""


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Деление на ноль невозможно")
    return a / b


def get_number(prompt: str) -> float:
    while True:
        raw = input(prompt).strip().replace(",", ".")
        try:
            return float(raw)
        except ValueError:
            print("Ошибка: введите число.")


def main() -> None:
    print("=== Базовый калькулятор ===")
    print("Доступные операции: +  -  *  /")

    first = get_number("Введите первое число: ")
    operation = input("Выберите операцию (+, -, *, /): ").strip()
    second = get_number("Введите второе число: ")

    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }

    if operation not in operations:
        print("Ошибка: неизвестная операция.")
        return

    try:
        result = operations[operation](first, second)
    except ZeroDivisionError as error:
        print(f"Ошибка: {error}")
        return

    print(f"Результат: {result}")


if __name__ == "__main__":
    main()
