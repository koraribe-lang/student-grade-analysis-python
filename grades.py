"""Demonstration: validated grade averages using synthetic data."""
from math import isfinite

def average(grades):
    values = list(grades)
    if not values:
        raise ValueError('At least one grade is required')
    try:
        valid = all(
            not isinstance(grade, bool) and 0 <= grade <= 100 and isfinite(grade)
            for grade in values
        )
    except (TypeError, ArithmeticError) as exc:
        raise ValueError('Grades must be finite and between 0 and 100') from exc
    if not valid:
        raise ValueError('Grades must be finite and between 0 and 100')
    return sum(values) / len(values)

def student_status(grades):
    result = average(grades)
    if result >= 60:
        return "Approved"
    return "Recovery"


if __name__ == '__main__':
    demo = [80, 90, 70]
    print(f'Average: {average(demo):.2f}')
    print(student_status(demo))
