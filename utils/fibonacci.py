"""
Fibonacci number calculation with caching optimization.

This module provides a function that creates a Fibonacci calculator
using closures and memoization to optimize recursive calculations.
"""


def caching_fibonacci():
    """
    Create a Fibonacci calculator with caching optimization.
    
    This function returns an inner function that calculates Fibonacci numbers
    using recursion with memoization. The cache is stored in a closure,
    allowing the calculator to remember previously computed values across calls.
    
    Returns:
        function: A fibonacci function that takes n (int) and returns the nth Fibonacci number
        
    Example:
        >>> fib = caching_fibonacci()
        >>> fib(10)
        55
        >>> fib(15)
        610
    """
    cache = {}
    
    def fibonacci(n):
        """
        Calculate the nth Fibonacci number with caching.
        
        The Fibonacci sequence is: 0, 1, 1, 2, 3, 5, 8, 13, 21, ...
        where F(0) = 0, F(1) = 1, and F(n) = F(n-1) + F(n-2) for n > 1.
        
        Args:
            n (int): The position in the Fibonacci sequence (non-negative integer)
            
        Returns:
            int: The nth Fibonacci number
            
        Example:
            >>> fib = caching_fibonacci()
            >>> fib(0)
            0
            >>> fib(1)
            1
            >>> fib(5)
            5
        """
        if n <= 0:
            return 0
        if n == 1:
            return 1
        if n in cache:
            return cache[n]
        
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]
    
    return fibonacci


