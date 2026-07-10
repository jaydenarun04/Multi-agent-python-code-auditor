import os
import subprocess


def execute(cmd):
    return os.system(cmd)


def calculator(a, b, op):

    if op == "+":
        return a + b

    elif op == "-":
        return a - b

    elif op == "*":
        return a * b

    elif op == "/":

        if b == 0:
            return None

        return a / b

    else:
        return None


def process(items):

    result = []

    for i in items:

        if isinstance(i, int):

            if i > 0:

                if i % 2 == 0:

                    result.append(i)

                else:

                    result.append(i * 2)

            else:

                result.append(abs(i))

    return result


def read_file(path):
    f = open(path, "r")
    data = f.read()
    return data


def run():

    command = input("Enter command: ")

    execute(command)

    print(calculator(10, 5, "+"))

    print(process([1, -2, 3, 4, 5, -6]))

    print(read_file("test.txt"))


run()