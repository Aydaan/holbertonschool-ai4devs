#!/usr/bin/python3
"""Calculate the average of numbers."""


def calculate_average(numbers):
    if len(numbers) == 0:
        return 0

    total = 0
    for number in numbers:
        total += number

    average = total / len(numbers)
    print("Average:", average)
    return average


values = [10, 20, 30, 40]
result = calculate_average(values)
print(result)
