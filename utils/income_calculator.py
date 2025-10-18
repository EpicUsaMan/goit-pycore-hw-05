"""
Income calculation utilities using generators.

This module provides functions for extracting numeric values from text
and calculating total income using Python generators.
"""

import re
from typing import Callable, Generator


def generator_numbers(text: str) -> Generator[float, None, None]:
    """
    Extract all real numbers from text that are separated by spaces.
    
    This generator function identifies all real numbers in the input text
    using regular expressions. Numbers are considered valid if they are
    clearly separated by spaces on both sides.
    
    Args:
        text (str): Input text containing numbers separated by spaces
        
    Yields:
        float: Each real number found in the text
        
    Example:
        >>> text = "Income: 1000.01 and 27.45 dollars."
        >>> list(generator_numbers(text))
        [1000.01, 27.45]
    """
    pattern = r'\b\d+\.\d+\b'
    matches = re.finditer(pattern, text)
    
    for match in matches:
        yield float(match.group())


def sum_profit(text: str, func: Callable[[str], Generator[float, None, None]]) -> float:
    """
    Calculate total profit by summing all numbers extracted from text.
    
    This function uses a generator function to extract numbers from text
    and calculates their sum to determine the total income.
    
    Args:
        text (str): Input text containing income values separated by spaces
        func (Callable): Generator function that extracts numbers from text
        
    Returns:
        float: Total sum of all numbers found in the text
        
    Example:
        >>> text = "Income parts: 1000.01 and 27.45 and 324.00 dollars."
        >>> sum_profit(text, generator_numbers)
        1351.46
    """
    return sum(func(text))


