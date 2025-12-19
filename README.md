# Library Management System

This project demonstrates a simple library management system implemented in Python. It is designed to teach students about code complexity analysis using various tools.

## Features

- Manage books, users, and borrowing records
- Search and filter books
- Calculate overdue fines
- Complex algorithms for demonstration

## Installation

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`

## Usage

Run the main application: `python main.py`

## Code Complexity Analysis

This project includes examples of code with varying complexity levels. Use the following tools to analyze:

- **Radon**: `radon cc lib/ -a` (cyclomatic complexity)
- **McCabe**: `python -m mccabe lib/*.py`
- **Pylint**: `pylint lib/`

### Example Analysis

Run `python analyze.py` to see complexity metrics for the project.

## Project Structure

- `lib/`: Core library modules
  - `book.py`: Book class and related functions
  - `library.py`: Library management logic
  - `user.py`: User class
- `main.py`: Entry point
- `analyze.py`: Script to run complexity analysis
- `requirements.txt`: Dependencies
- `README.md`: This file