# Student Grade Analysis System

## Overview

Inspired by my professional background in education,
this Python portfolio project demonstrates practical
grade calculation, data validation, and automated testing.

## Features

- Calculates student grade averages.
- Validates grades between 0 and 100.
- Handles empty lists and invalid numerical values.
- Classifies students as Approved or Recovery.
- Uses 60 points as the minimum passing grade.

## Technologies

- Python 3 (verified on 3.12.16)
- Python unittest framework
- Error handling
- Input validation
- Modular programming

## Project Structure

- grades.py: Main application.
- test_grades.py: Automated unit tests.
- README.md: Project documentation.

## How to Run

    python grades.py

## How to Run Tests

    python -m unittest -v

## Test Results

All 11 unit tests passed on Python 3.12.16. Run the commands above
to reproduce the checks locally.

## Input, output, and design

`average` accepts a non-empty iterable of finite numeric grades in [0, 100].
It iterates once over the caller's input by creating a list, which supports
generators and leaves the caller's list untouched. This uses O(n) time and
O(n) auxiliary space. Booleans, strings, and out-of-range values raise
`ValueError` when supplied as grades.

For input `[80, 90, 70]`, the demo prints `Average: 80.00` and `Approved`.
The classification uses the unrounded average. Tests pin the passing threshold
with `[60]` and `[59.99]`, and cover non-finite grades and invalid types.

## Project Purpose

This educational portfolio project focuses on
student grade analysis, data validation,
modular programming, and automated software
testing using synthetic student data.

## Portfolio Owner

Karine Nadya Costa Ribeiro Silva

Systems Analysis and Development
Python | Java | C++
AI Training and Evaluation | Education
Brazil
