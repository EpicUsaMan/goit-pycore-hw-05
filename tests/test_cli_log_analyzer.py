"""
Tests for the log analyzer CLI module.

Tests the command-line interface for log file analysis,
including argument parsing, file handling, and error cases.
"""

import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

import pytest

# Import the main function from CLI
sys.path.insert(0, str(__file__).split('tests')[0])
from cli.log_analyzer import main


class TestLogAnalyzerCLI:
    """Test suite for log analyzer CLI main function."""

    def test_main_no_arguments(self, capsys):
        """Test CLI when no arguments are provided."""
        with patch.object(sys, 'argv', ['cli/log_analyzer.py']):
            with pytest.raises(SystemExit) as exc_info:
                main()
        
        assert exc_info.value.code == 1
        captured = capsys.readouterr()
        assert "Usage:" in captured.out
        assert "python cli/log_analyzer.py" in captured.out

    def test_main_with_valid_log_file(self, capsys):
        """Test CLI with a valid log file."""
        content = """2024-01-22 08:30:01 INFO User logged in successfully.
2024-01-22 09:00:45 ERROR Database connection failed.
2024-01-22 10:15:30 INFO Data processed.
2024-01-22 11:30:00 WARNING Low memory warning.
"""
        
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log', encoding='utf-8') as f:
            f.write(content)
            temp_file = f.name
        
        try:
            with patch.object(sys, 'argv', ['cli/log_analyzer.py', temp_file]):
                main()
            
            captured = capsys.readouterr()
            assert "Рівень логування | Кількість" in captured.out
            assert "INFO" in captured.out
            assert "ERROR" in captured.out
        finally:
            Path(temp_file).unlink()

    def test_main_with_log_file_and_filter_level(self, capsys):
        """Test CLI with log file and specific level filter."""
        content = """2024-01-22 08:30:01 INFO Message 1.
2024-01-22 09:00:45 ERROR Error message.
2024-01-22 10:15:30 INFO Message 2.
"""
        
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log', encoding='utf-8') as f:
            f.write(content)
            temp_file = f.name
        
        try:
            with patch.object(sys, 'argv', ['cli/log_analyzer.py', temp_file, 'error']):
                main()
            
            captured = capsys.readouterr()
            assert "Рівень логування | Кількість" in captured.out
            assert "Деталі логів для рівня 'ERROR'" in captured.out
            assert "Error message" in captured.out
        finally:
            Path(temp_file).unlink()

    def test_main_with_nonexistent_file(self, capsys):
        """Test CLI with non-existent file path."""
        with patch.object(sys, 'argv', ['cli/log_analyzer.py', '/nonexistent/file.log']):
            with pytest.raises(SystemExit) as exc_info:
                main()
        
        assert exc_info.value.code == 1
        captured = capsys.readouterr()
        assert "File" in captured.out or "not found" in captured.out

    def test_main_with_empty_log_file(self, capsys):
        """Test CLI with an empty log file."""
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log', encoding='utf-8') as f:
            temp_file = f.name
        
        try:
            with patch.object(sys, 'argv', ['cli/log_analyzer.py', temp_file]):
                main()
            
            captured = capsys.readouterr()
            assert "Warning: No valid log entries found" in captured.out
        finally:
            Path(temp_file).unlink()

    def test_main_with_invalid_log_lines(self, capsys):
        """Test CLI with file containing invalid log lines."""
        content = """2024-01-22 08:30:01 INFO Valid log line.
This is not a valid log line
2024-01-22 09:00:45 ERROR Another valid line.
Completely invalid
"""
        
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log', encoding='utf-8') as f:
            f.write(content)
            temp_file = f.name
        
        try:
            with patch.object(sys, 'argv', ['cli/log_analyzer.py', temp_file]):
                main()
            
            captured = capsys.readouterr()
            assert "Рівень логування | Кількість" in captured.out
        finally:
            Path(temp_file).unlink()

    def test_main_filter_level_case_insensitive(self, capsys):
        """Test that filter level is case-insensitive."""
        content = """2024-01-22 08:30:01 INFO Message 1.
2024-01-22 09:00:45 ERROR Error message.
2024-01-22 10:15:30 INFO Message 2.
"""
        
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log', encoding='utf-8') as f:
            f.write(content)
            temp_file = f.name
        
        try:
            # Test with lowercase
            with patch.object(sys, 'argv', ['cli/log_analyzer.py', temp_file, 'info']):
                main()
            
            captured = capsys.readouterr()
            assert "Деталі логів для рівня 'INFO'" in captured.out
        finally:
            Path(temp_file).unlink()

    def test_main_filter_level_no_matches(self, capsys):
        """Test filter when no logs match the specified level."""
        content = """2024-01-22 08:30:01 INFO Message 1.
2024-01-22 09:00:45 INFO Message 2.
2024-01-22 10:15:30 INFO Message 3.
"""
        
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log', encoding='utf-8') as f:
            f.write(content)
            temp_file = f.name
        
        try:
            with patch.object(sys, 'argv', ['cli/log_analyzer.py', temp_file, 'ERROR']):
                main()
            
            captured = capsys.readouterr()
            assert "No log entries found for level 'ERROR'" in captured.out
        finally:
            Path(temp_file).unlink()

    def test_main_display_multiple_log_levels(self, capsys):
        """Test CLI displays statistics for all log levels."""
        content = """2024-01-22 08:30:01 INFO Message 1.
2024-01-22 08:31:01 INFO Message 2.
2024-01-22 09:00:45 ERROR Error 1.
2024-01-22 09:01:45 ERROR Error 2.
2024-01-22 09:02:45 ERROR Error 3.
2024-01-22 10:15:30 DEBUG Debug message.
2024-01-22 10:16:30 WARNING Warning message.
"""
        
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log', encoding='utf-8') as f:
            f.write(content)
            temp_file = f.name
        
        try:
            with patch.object(sys, 'argv', ['cli/log_analyzer.py', temp_file]):
                main()
            
            captured = capsys.readouterr()
            assert "Рівень логування | Кількість" in captured.out
            assert "INFO" in captured.out
            assert "ERROR" in captured.out
            assert "DEBUG" in captured.out
            assert "WARNING" in captured.out
        finally:
            Path(temp_file).unlink()

    def test_main_filter_and_display_details(self, capsys):
        """Test filter displays detailed log entries."""
        content = """2024-01-22 08:30:01 INFO User login.
2024-01-22 09:00:45 ERROR Database failed.
2024-01-22 10:15:30 INFO Data sync.
2024-01-22 11:00:00 ERROR Connection timeout.
"""
        
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log', encoding='utf-8') as f:
            f.write(content)
            temp_file = f.name
        
        try:
            with patch.object(sys, 'argv', ['cli/log_analyzer.py', temp_file, 'ERROR']):
                main()
            
            captured = capsys.readouterr()
            assert "Database failed" in captured.out
            assert "Connection timeout" in captured.out
        finally:
            Path(temp_file).unlink()

    def test_main_with_special_characters_in_messages(self, capsys):
        """Test CLI with special characters in log messages."""
        content = """2024-01-22 08:30:01 INFO User: "admin" logged in.
2024-01-22 09:00:45 ERROR Connection @ server:5432 failed!
2024-01-22 10:15:30 WARNING Low disk (99%) - cleanup needed.
"""
        
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log', encoding='utf-8') as f:
            f.write(content)
            temp_file = f.name
        
        try:
            with patch.object(sys, 'argv', ['cli/log_analyzer.py', temp_file]):
                main()
            
            captured = capsys.readouterr()
            assert "Рівень логування | Кількість" in captured.out
        finally:
            Path(temp_file).unlink()

    def test_main_with_unicode_in_messages(self, capsys):
        """Test CLI with Unicode characters in log messages."""
        content = """2024-01-22 08:30:01 INFO Користувач вібе увійшов.
2024-01-22 09:00:45 ERROR Помилка підключення до бази даних.
2024-01-22 10:15:30 DEBUG Дані синхронізовані.
"""
        
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log', encoding='utf-8') as f:
            f.write(content)
            temp_file = f.name
        
        try:
            with patch.object(sys, 'argv', ['cli/log_analyzer.py', temp_file]):
                main()
            
            captured = capsys.readouterr()
            assert "Рівень логування | Кількість" in captured.out
        finally:
            Path(temp_file).unlink()

    def test_main_large_log_file(self, capsys):
        """Test CLI with a large number of log entries."""
        lines = []
        for i in range(100):
            level = ["INFO", "ERROR", "WARNING", "DEBUG"][i % 4]
            lines.append(f"2024-01-22 {i//60:02d}:{i%60:02d}:00 {level} Log message {i}.\n")
        
        content = "".join(lines)
        
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log', encoding='utf-8') as f:
            f.write(content)
            temp_file = f.name
        
        try:
            with patch.object(sys, 'argv', ['cli/log_analyzer.py', temp_file]):
                main()
            
            captured = capsys.readouterr()
            assert "Рівень логування | Кількість" in captured.out
        finally:
            Path(temp_file).unlink()

    def test_main_examples_in_usage(self, capsys):
        """Test that usage message shows correct examples."""
        with patch.object(sys, 'argv', ['cli/log_analyzer.py']):
            with pytest.raises(SystemExit):
                main()
        
        captured = capsys.readouterr()
        assert "logs/application.log" in captured.out
        assert "Example:" in captured.out
