
# Student Management System

## Project Description
A Python-based Student Management System developed using
Object-Oriented Programming, Python modules, packages,
and JSON file storage.

## Features
1. Add Student
2. Display All Students
3. Search Student
4. Update Student
5. Delete Student
6. Calculate Class Average
7. Input Validation
8. Duplicate Roll Number Prevention
9. Persistent JSON Storage
10. Unit Testing

## Technologies Used
- Python
- Object-Oriented Programming
- JSON
- unittest
- Virtual Environment

## Project Structure
- src/student_manager/ - Application modules
- tests/ - Unit tests
- data/ - JSON student records
- main.py - Application entry point

## Installation

Create virtual environment:

python -m venv .venv

Activate on Windows:

.\.venv\Scripts\Activate.ps1

## Run Application

$env:PYTHONPATH = "src"
python main.py

## Run Unit Tests

$env:PYTHONPATH = "src"
python -m unittest discover -s tests -v
