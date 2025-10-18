"""
Tests for the Fibonacci utility module.
"""

import pytest
from utils.fibonacci import caching_fibonacci


class TestCachingFibonacci:
    """Tests for caching_fibonacci function."""
    
    def test_fibonacci_base_case_zero(self):
        """Test that fibonacci(0) returns 0."""
        fib = caching_fibonacci()
        assert fib(0) == 0
    
    def test_fibonacci_base_case_one(self):
        """Test that fibonacci(1) returns 1."""
        fib = caching_fibonacci()
        assert fib(1) == 1
    
    def test_fibonacci_small_numbers(self):
        """Test fibonacci calculation for small numbers."""
        fib = caching_fibonacci()
        assert fib(2) == 1
        assert fib(3) == 2
        assert fib(4) == 3
        assert fib(5) == 5
    
    def test_fibonacci_example_from_task(self):
        """Test the examples provided in the task."""
        fib = caching_fibonacci()
        assert fib(10) == 55
        assert fib(15) == 610
    
    def test_fibonacci_sequence(self):
        """Test that the sequence is correct: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34."""
        fib = caching_fibonacci()
        expected_sequence = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
        for i, expected_value in enumerate(expected_sequence):
            assert fib(i) == expected_value
    
    def test_fibonacci_larger_number(self):
        """Test fibonacci calculation for a larger number."""
        fib = caching_fibonacci()
        assert fib(20) == 6765
    
    def test_fibonacci_negative_number(self):
        """Test that negative numbers return 0."""
        fib = caching_fibonacci()
        assert fib(-1) == 0
        assert fib(-5) == 0
    
    def test_fibonacci_caching_works(self):
        """Test that caching works by calling the same value multiple times."""
        fib = caching_fibonacci()
        first_call = fib(15)
        second_call = fib(15)
        assert first_call == second_call == 610
    
    def test_fibonacci_cache_persists_across_calls(self):
        """Test that cache persists when calculating increasing values."""
        fib = caching_fibonacci()
        fib(10)
        result = fib(15)
        assert result == 610
    
    def test_multiple_fibonacci_instances_independent(self):
        """Test that multiple instances have independent caches."""
        fib1 = caching_fibonacci()
        fib2 = caching_fibonacci()
        
        result1 = fib1(10)
        result2 = fib2(10)
        
        assert result1 == result2 == 55
    
    def test_fibonacci_very_large_number(self):
        """Test fibonacci calculation for a very large number (tests efficiency)."""
        fib = caching_fibonacci()
        result = fib(100)
        assert result == 354224848179261915075
    
    def test_fibonacci_ascending_order(self):
        """Test calculating fibonacci numbers in ascending order."""
        fib = caching_fibonacci()
        results = [fib(i) for i in range(11)]
        expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
        assert results == expected
    
    def test_fibonacci_descending_order(self):
        """Test calculating fibonacci numbers in descending order."""
        fib = caching_fibonacci()
        fib(10)
        assert fib(5) == 5
        assert fib(3) == 2


