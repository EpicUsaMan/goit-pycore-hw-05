"""
Tests for the income calculator utility module.
"""

import pytest
from utils.income_calculator import generator_numbers, sum_profit


class TestGeneratorNumbers:
    """Tests for generator_numbers function."""
    
    def test_extract_single_number(self):
        """Test extracting a single real number from text."""
        text = "The price is 100.50 dollars."
        result = list(generator_numbers(text))
        assert result == [100.50]
    
    def test_extract_multiple_numbers(self):
        """Test extracting multiple real numbers from text."""
        text = "Income: 1000.01 and 27.45 and 324.00 dollars."
        result = list(generator_numbers(text))
        assert result == [1000.01, 27.45, 324.00]
    
    def test_example_from_task(self):
        """Test the example provided in the task description."""
        text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
        result = list(generator_numbers(text))
        assert result == [1000.01, 27.45, 324.00]
    
    def test_no_numbers_in_text(self):
        """Test that empty list is returned when no numbers are present."""
        text = "This text has no decimal numbers."
        result = list(generator_numbers(text))
        assert result == []
    
    def test_numbers_with_spaces(self):
        """Test that numbers are correctly identified when surrounded by spaces."""
        text = "Values: 10.5 20.3 30.1"
        result = list(generator_numbers(text))
        assert result == [10.5, 20.3, 30.1]
    
    def test_numbers_with_punctuation(self):
        """Test that numbers followed by punctuation are extracted correctly."""
        text = "Prices: 15.99, 25.50, 35.75."
        result = list(generator_numbers(text))
        assert result == [15.99, 25.50, 35.75]
    
    def test_generator_is_lazy(self):
        """Test that generator_numbers returns a generator object."""
        text = "Value: 100.50"
        result = generator_numbers(text)
        assert hasattr(result, '__iter__')
        assert hasattr(result, '__next__')
    
    def test_integers_without_decimal_not_matched(self):
        """Test that integers without decimal point are not matched."""
        text = "Integer 100 and decimal 100.50"
        result = list(generator_numbers(text))
        assert result == [100.50]
    
    def test_zero_decimal_numbers(self):
        """Test extraction of numbers with zero decimal part."""
        text = "Values: 100.00 and 200.00"
        result = list(generator_numbers(text))
        assert result == [100.00, 200.00]
    
    def test_small_decimal_numbers(self):
        """Test extraction of small decimal numbers."""
        text = "Small values: 0.01 and 0.99"
        result = list(generator_numbers(text))
        assert result == [0.01, 0.99]


class TestSumProfit:
    """Tests for sum_profit function."""
    
    def test_sum_single_number(self):
        """Test summing a single number."""
        text = "Income: 100.50 dollars."
        result = sum_profit(text, generator_numbers)
        assert result == 100.50
    
    def test_sum_multiple_numbers(self):
        """Test summing multiple numbers."""
        text = "Income: 1000.01 and 27.45 and 324.00 dollars."
        result = sum_profit(text, generator_numbers)
        assert result == 1351.46
    
    def test_example_from_task(self):
        """Test the example provided in the task description."""
        text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
        result = sum_profit(text, generator_numbers)
        assert result == 1351.46
    
    def test_sum_with_no_numbers(self):
        """Test that sum is zero when no numbers are present."""
        text = "This text has no decimal numbers."
        result = sum_profit(text, generator_numbers)
        assert result == 0.0
    
    def test_sum_with_zero_values(self):
        """Test summing text with zero values."""
        text = "Values: 0.00 and 0.00"
        result = sum_profit(text, generator_numbers)
        assert result == 0.0
    
    def test_sum_with_mixed_values(self):
        """Test summing various decimal numbers."""
        text = "Income parts: 100.25 and 50.50 and 25.25"
        result = sum_profit(text, generator_numbers)
        assert result == 176.00
    
    def test_sum_with_large_numbers(self):
        """Test summing large decimal numbers."""
        text = "Large amounts: 10000.99 and 5000.01"
        result = sum_profit(text, generator_numbers)
        assert result == 15001.00
    
    def test_sum_uses_provided_generator(self):
        """Test that sum_profit uses the provided generator function."""
        def custom_generator(text):
            """Custom generator for testing."""
            yield 10.0
            yield 20.0
        
        text = "Any text"
        result = sum_profit(text, custom_generator)
        assert result == 30.0
    
    def test_sum_precision(self):
        """Test that sum maintains decimal precision."""
        text = "Values: 0.01 and 0.02 and 0.03"
        result = sum_profit(text, generator_numbers)
        assert abs(result - 0.06) < 0.0001


