import math


class Calculator:

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Division by zero")
        return a / b


def factorial(number):
    if number < 0:
        raise ValueError("Negative numbers are not allowed")
    return math.factorial(number)


def find_even_numbers(numbers):
    even_numbers = []

    for num in numbers:
        if num % 2 == 0:
            even_numbers.append(num)

    return even_numbers


def main():
    calc = Calculator()

    print(calc.add(10, 5))
    print(calc.subtract(10, 5))
    print(calc.multiply(10, 5))
    print(calc.divide(10, 2))

    values = [1, 2, 3, 4, 5, 6, 7, 8]
    print(find_even_numbers(values))

    print(factorial(5))


if __name__ == "__main__":
    main()