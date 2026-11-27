"""Demonstration: validated grade averages using synthetic data."""
from math import isfinite

def average(grades):
    values = list(grades)
    if not values:
        raise ValueError('At least one grade is required')
    if any(not isfinite(x) or not 0 <= x <= 100 for x in values):
        raise ValueError('Grades must be finite and between 0 and 100')
    return sum(values) / len(values)

if __name__ == '__main__':
    print(f'Average: {average([80, 90, 70]):.2f}')


def student_status(grades):
    result = average(grades)
    if result >= 60:
        return "Approved"
    return "Recovery"


if __name__ == '__main__':
    print(student_status([80, 90, 70]))