"""
Log file analyzer CLI.

Command-line interface for analyzing log files. Displays statistics
about log levels and optionally filters logs by a specific level.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from utils.log_analyzer import (
    load_logs,
    filter_logs_by_level,
    count_logs_by_level,
    display_log_counts
)


def main():
    """
    Main function for the log analyzer CLI.
    
    Usage:
        python cli/log_analyzer.py <log_file_path> [log_level]
        
    Arguments:
        log_file_path: Path to the log file to analyze (required)
        log_level: Optional log level to filter (e.g., 'ERROR', 'INFO')
    """
    if len(sys.argv) < 2:
        print("Usage: python cli/log_analyzer.py <log_file_path> [log_level]")
        print("Example: python cli/log_analyzer.py logs/application.log")
        print("Example: python cli/log_analyzer.py logs/application.log error")
        sys.exit(1)
    
    log_file_path = sys.argv[1]
    log_level = sys.argv[2].upper() if len(sys.argv) > 2 else None
    
    try:
        logs = load_logs(log_file_path)
        
        if not logs:
            print(f"Warning: No valid log entries found in {log_file_path}")
            return
        
        counts = count_logs_by_level(logs)
        display_log_counts(counts)
        
        if log_level:
            print(f"\nДеталі логів для рівня '{log_level}':")
            filtered_logs = filter_logs_by_level(logs, log_level)
            
            if not filtered_logs:
                print(f"No log entries found for level '{log_level}'")
            else:
                for log in filtered_logs:
                    print(f"{log['date']} {log['time']} - {log['message']}")
    
    except FileNotFoundError:
        print(f"Error: File '{log_file_path}' not found.")
        sys.exit(1)
    except PermissionError:
        print(f"Error: Permission denied when reading '{log_file_path}'.")
        sys.exit(1)
    except Exception as e:
        print(f"Error: An unexpected error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()


