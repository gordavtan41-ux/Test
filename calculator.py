#!/usr/bin/env python3
"""Консольный инженерный калькулятор."""

from __future__ import annotations

import math
from typing import Callable


BinaryOperation = Callable[[float, float], float]
UnaryOperation = Callable[[float], float]


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Деление на ноль невозможно")
    return a / b


def power(a: float, b: float) -> float:
    return a**b


def modulus(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Остаток от деления на ноль невозможен")
    return a % b


def root(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Нулевая степень корня недопустима")
    if a < 0 and b % 2 == 0:
        raise ValueError("Корень чётной степени из отрицательного числа не существует в R")
    return math.copysign(abs(a) ** (1 / b), a)


def square_root(a: float) -> float:
    if a < 0:
        raise ValueError("Квадратный корень из отрицательного числа не существует в R")
    return math.sqrt(a)


def natural_log(a: float) -> float:
    if a <= 0:
        raise ValueError("ln определён только для положительных чисел")
    return math.log(a)


def log10(a: float) -> float:
    if a <= 0:
        raise ValueError("log10 определён только для положительных чисел")
    return math.log10(a)


def sine_deg(a: float) -> float:
    return math.sin(math.radians(a))


def cosine_deg(a: float) -> float:
    return math.cos(math.radians(a))


def tangent_deg(a: float) -> float:
    cosine = math.cos(math.radians(a))
    if math.isclose(cosine, 0.0, abs_tol=1e-12):
        raise ValueError("tan не определён для этого угла")
    return math.tan(math.radians(a))


def get_number(prompt: str) -> float:
    while True:
        raw = input(prompt).strip().lower().replace(",", ".")
        if raw == "pi":
            return math.pi
        if raw == "e":
            return math.e

        try:
            return float(raw)
        except ValueError:
            print("Ошибка: введите число (или константу pi/e).")


def print_menu() -> None:
    print("\n=== Инженерный калькулятор ===")
    print("Бинарные операции: +  -  *  /  ^  %  root")
    print("Унарные операции : sqrt  sin  cos  tan  ln  log10")
    print("Константы: pi, e")
    print("Введите 'exit' для выхода")


def main() -> None:
    binary_operations: dict[str, BinaryOperation] = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
        "^": power,
        "%": modulus,
        "root": root,
    }

    unary_operations: dict[str, UnaryOperation] = {
        "sqrt": square_root,
        "sin": sine_deg,
        "cos": cosine_deg,
        "tan": tangent_deg,
        "ln": natural_log,
        "log10": log10,
    }

    while True:
        print_menu()
        operation = input("Выберите операцию: ").strip().lower()

        if operation == "exit":
            print("Работа завершена.")
            return

        if operation in unary_operations:
            value = get_number("Введите число: ")
            try:
                result = unary_operations[operation](value)
            except ValueError as error:
                print(f"Ошибка: {error}")
                continue

            print(f"Результат: {result}")
            continue

        if operation in binary_operations:
            first = get_number("Введите первое число: ")
            second = get_number("Введите второе число: ")
            try:
                result = binary_operations[operation](first, second)
            except ValueError as error:
                print(f"Ошибка: {error}")
                continue

            print(f"Результат: {result}")
            continue

        print("Ошибка: неизвестная операция.")


if __name__ == "__main__":
    main()
