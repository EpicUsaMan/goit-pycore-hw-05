# Python Core Homework 05

[![Coverage Badge](coverage.svg)](htmlcov/index.html)

This project contains utilities for contact management and Fibonacci number calculation with advanced Python techniques including closures, decorators, and error handling.

## Python Version

Python 3.8 or higher required

## Project Structure

```
goit-pycore-hw-05/
├── README.md
├── main.py                 # Main script for log file analysis
├── cli/                    # Command-line interface implementations
│   ├── assistant_bot.py   # CLI for contact management bot
│   └── log_analyzer.py    # CLI for log file analysis
├── utils/                  # Utility modules
│   ├── assistant_bot.py   # Contact management utilities
│   ├── fibonacci.py       # Fibonacci calculation with caching
│   ├── income_calculator.py # Income calculation using generators
│   └── log_analyzer.py    # Log file parsing and analysis
├── tests/                  # Test files
│   ├── test_assistant_bot.py
│   ├── test_fibonacci.py
│   ├── test_income_calculator.py
│   └── test_log_analyzer.py
└── logs/                   # Sample log files
    └── application.log    # Example log file
```

## CLI Functionality

### Assistant Bot

The assistant bot is a simple command-line interface for managing contacts. It allows you to store names and phone numbers, search for contacts, update phone numbers, and display all stored contacts.

**How to run:**
```bash
python cli/assistant_bot.py
```

**Available commands:**
- `hello` - Greet the bot
- `add [name] [phone]` - Add a new contact
- `change [name] [phone]` - Update an existing contact's phone number
- `phone [name]` - Show the phone number for a contact
- `all` - Display all stored contacts
- `close` or `exit` - Exit the bot

### Log Analyzer

The log analyzer is a command-line tool for analyzing log files. It displays statistics about log levels and can filter logs by a specific level.

**How to run:**
```bash
# Display statistics for all log levels
python main.py logs/application.log

# Display statistics and filter by specific level
python main.py logs/application.log error

# Alternative: use the CLI module directly
python cli/log_analyzer.py logs/application.log
```

**Log file format:**
```
YYYY-MM-DD HH:MM:SS LEVEL Message text
```

Example:
```
2024-01-22 08:30:01 INFO User logged in successfully.
2024-01-22 09:00:45 ERROR Database connection failed.
```

## Utilities

### assistant_bot

Contact management utility functions for storing and retrieving contact information. Uses decorators for error handling.

**Decorator:**
- `input_error(func)` - Decorator for handling input errors (ValueError, KeyError, IndexError). Catches exceptions and returns user-friendly error messages instead of raising exceptions.

**Functions:**
- `parse_input(user_input)` - Parse user input into command and arguments
- `add_contact(args, contacts)` - Add a new contact to the contacts dictionary (decorated with @input_error)
- `change_contact(args, contacts)` - Update an existing contact's phone number (decorated with @input_error)
- `show_phone(args, contacts)` - Display the phone number for a specific contact (decorated with @input_error)
- `show_all(contacts)` - Display all stored contacts with their phone numbers

**Error Handling:**
All command functions use the `@input_error` decorator which handles:
- **ValueError** - Returns "Enter the argument for the command"
- **KeyError** - Returns "Contact not found."
- **IndexError** - Returns "Enter the argument for the command"

This ensures the bot continues running even when users provide invalid input.

### fibonacci

Fibonacci number calculation with caching optimization using closures.

**Functions:**
- `caching_fibonacci()` - Create a Fibonacci calculator with caching optimization. Returns a closure function that calculates Fibonacci numbers using recursion with memoization. The cache persists across multiple calls, significantly improving performance for repeated calculations.

**Example usage:**
```python
from utils.fibonacci import caching_fibonacci

# Create a fibonacci calculator
fib = caching_fibonacci()

# Calculate Fibonacci numbers
print(fib(10))  # Output: 55
print(fib(15))  # Output: 610
print(fib(20))  # Output: 6765
```

The caching mechanism ensures that each Fibonacci number is calculated only once, with subsequent requests returning the cached value. This makes the function extremely efficient even for large numbers.

### income_calculator

Income calculation utilities using Python generators to extract and sum numeric values from text.

**Functions:**
- `generator_numbers(text)` - Generator function that extracts all real numbers (floating-point) from text. Numbers must be clearly separated by spaces on both sides. Uses regular expressions to identify decimal numbers in format like 123.45.
- `sum_profit(text, func)` - Calculate total profit by summing all numbers extracted from text using a generator function. Takes a text string and a generator function as parameters.

**Example usage:**
```python
from utils.income_calculator import generator_numbers, sum_profit

# Extract numbers from text
text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."

# Calculate total income
total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}")  # Output: Загальний дохід: 1351.46

# Or use the generator directly
numbers = list(generator_numbers(text))
print(numbers)  # Output: [1000.01, 27.45, 324.0]
```

This utility demonstrates the power of Python generators for lazy evaluation and efficient processing of text data.

### log_analyzer

Log file analysis utilities for parsing, filtering, and analyzing log files with various logging levels.

**Functions:**
- `parse_log_line(line)` - Parse a single log line into its components (date, time, level, message). Returns a dictionary with parsed components.
- `load_logs(file_path)` - Load and parse all log entries from a file. Returns a list of parsed log dictionaries.
- `filter_logs_by_level(logs, level)` - Filter log entries by a specific logging level using functional programming (filter + lambda).
- `count_logs_by_level(logs)` - Count the number of log entries for each logging level. Returns a dictionary with counts.
- `display_log_counts(counts)` - Display log level statistics in a formatted table.

**Example usage:**
```python
from utils.log_analyzer import (
    load_logs,
    filter_logs_by_level,
    count_logs_by_level,
    display_log_counts
)

# Load logs from file
logs = load_logs('logs/application.log')

# Display statistics
counts = count_logs_by_level(logs)
display_log_counts(counts)

# Filter by specific level
error_logs = filter_logs_by_level(logs, 'ERROR')
for log in error_logs:
    print(f"{log['date']} {log['time']} - {log['message']}")
```

**Output example:**
```
Рівень логування | Кількість
-----------------|----------
INFO             | 4
DEBUG            | 3
ERROR            | 2
WARNING          | 1
```

This utility demonstrates functional programming techniques (lambda functions, filter) and robust error handling for file operations.

## Running Tests

This project uses `pytest` for testing. Make sure you have pytest installed:

```bash
pip install -r requirements.txt
```

**Run all tests:**
```bash
pytest
```

**Run all tests with verbose output:**
```bash
pytest -v
```

**Run specific test file:**
```bash
pytest tests/test_assistant_bot.py
pytest tests/test_fibonacci.py
pytest tests/test_income_calculator.py
pytest tests/test_log_analyzer.py
```

**Run a specific test class:**
```bash
pytest tests/test_fibonacci.py::TestCachingFibonacci
```

**Run a specific test function:**
```bash
pytest tests/test_fibonacci.py::TestCachingFibonacci::test_fibonacci_example_from_task
```

**Run tests with coverage report:**
```bash
pytest --cov=utils --cov=cli --cov-report=html --cov-report=xml --cov-report=term
```

## Dependencies

- Python 3.8+
- pytest - testing framework
- pytest-cov - pytest plugin for measuring code coverage
- coverage - code coverage measurement tool
- coverage-badge - generates coverage badges in SVG format


## License

This project is created as homework for the Python Core course of Neoversity.

