"""
Log file analysis utilities.

This module provides functions for parsing, filtering, and analyzing log files.
Supports standard log formats with date, time, level, and message components.
"""

from typing import Dict, List


def parse_log_line(line: str) -> Dict[str, str]:
    """
    Parse a single log line into its components.
    
    Expected log format: "YYYY-MM-DD HH:MM:SS LEVEL Message text"
    Example: "2024-01-22 08:30:01 INFO User logged in successfully."
    
    Args:
        line (str): A single line from the log file
        
    Returns:
        dict: Dictionary with keys 'date', 'time', 'level', 'message'
              Returns empty dict if line format is invalid
              
    Example:
        >>> parse_log_line("2024-01-22 08:30:01 INFO User logged in")
        {'date': '2024-01-22', 'time': '08:30:01', 'level': 'INFO', 'message': 'User logged in'}
    """
    try:
        parts = line.strip().split(' ', 3)
        if len(parts) < 4:
            return {}
        
        return {
            'date': parts[0],
            'time': parts[1],
            'level': parts[2],
            'message': parts[3]
        }
    except Exception:
        return {}


def load_logs(file_path: str) -> List[Dict[str, str]]:
    """
    Load and parse all log entries from a file.
    
    Reads the log file line by line and parses each line into a dictionary.
    Invalid lines are skipped silently.
    
    Args:
        file_path (str): Path to the log file
        
    Returns:
        list: List of dictionaries, each representing a parsed log entry
        
    Raises:
        FileNotFoundError: If the log file doesn't exist
        PermissionError: If the file cannot be read due to permissions
        
    Example:
        >>> logs = load_logs("path/to/logfile.log")
        >>> len(logs)
        10
    """
    logs = []
    
    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            parsed_line = parse_log_line(line)
            if parsed_line:
                logs.append(parsed_line)
    
    return logs


def filter_logs_by_level(logs: List[Dict[str, str]], level: str) -> List[Dict[str, str]]:
    """
    Filter log entries by a specific logging level.
    
    Uses functional programming with filter and lambda to extract logs
    matching the specified level (case-insensitive).
    
    Args:
        logs (list): List of parsed log entries (dictionaries)
        level (str): The logging level to filter by (e.g., 'INFO', 'ERROR')
        
    Returns:
        list: Filtered list of log entries matching the specified level
        
    Example:
        >>> logs = [{'level': 'INFO', 'message': 'Test'}, {'level': 'ERROR', 'message': 'Error'}]
        >>> filter_logs_by_level(logs, 'ERROR')
        [{'level': 'ERROR', 'message': 'Error'}]
    """
    return list(filter(lambda log: log['level'].upper() == level.upper(), logs))


def count_logs_by_level(logs: List[Dict[str, str]]) -> Dict[str, int]:
    """
    Count the number of log entries for each logging level.
    
    Args:
        logs (list): List of parsed log entries (dictionaries)
        
    Returns:
        dict: Dictionary with logging levels as keys and counts as values
        
    Example:
        >>> logs = [{'level': 'INFO'}, {'level': 'ERROR'}, {'level': 'INFO'}]
        >>> count_logs_by_level(logs)
        {'INFO': 2, 'ERROR': 1}
    """
    counts = {}
    
    for log in logs:
        level = log['level']
        counts[level] = counts.get(level, 0) + 1
    
    return counts


def display_log_counts(counts: Dict[str, int]) -> None:
    """
    Display log level statistics in a formatted table.
    
    Prints a table showing the count of log entries for each level.
    
    Args:
        counts (dict): Dictionary with logging levels as keys and counts as values
        
    Example:
        >>> counts = {'INFO': 4, 'ERROR': 2, 'DEBUG': 3, 'WARNING': 1}
        >>> display_log_counts(counts)
        Рівень логування | Кількість
        -----------------|----------
        INFO             | 4
        ERROR            | 2
        DEBUG            | 3
        WARNING          | 1
    """
    print("Рівень логування | Кількість")
    print("-----------------|----------")
    
    for level, count in counts.items():
        print(f"{level:<16} | {count}")


