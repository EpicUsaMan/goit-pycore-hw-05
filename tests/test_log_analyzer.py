"""
Tests for the log analyzer utility module.
"""

import pytest
import tempfile
import os
from utils.log_analyzer import (
    parse_log_line,
    load_logs,
    filter_logs_by_level,
    count_logs_by_level,
    display_log_counts
)


class TestParseLogLine:
    """Tests for parse_log_line function."""
    
    def test_parse_valid_log_line(self):
        """Test parsing a valid log line."""
        line = "2024-01-22 08:30:01 INFO User logged in successfully."
        result = parse_log_line(line)
        
        assert result['date'] == '2024-01-22'
        assert result['time'] == '08:30:01'
        assert result['level'] == 'INFO'
        assert result['message'] == 'User logged in successfully.'
    
    def test_parse_log_line_with_long_message(self):
        """Test parsing a log line with a message containing spaces."""
        line = "2024-01-22 09:00:45 ERROR Database connection failed with error code 500."
        result = parse_log_line(line)
        
        assert result['date'] == '2024-01-22'
        assert result['time'] == '09:00:45'
        assert result['level'] == 'ERROR'
        assert result['message'] == 'Database connection failed with error code 500.'
    
    def test_parse_log_line_different_levels(self):
        """Test parsing log lines with different levels."""
        test_cases = [
            ("2024-01-22 08:30:01 INFO Message", "INFO"),
            ("2024-01-22 08:30:01 ERROR Message", "ERROR"),
            ("2024-01-22 08:30:01 DEBUG Message", "DEBUG"),
            ("2024-01-22 08:30:01 WARNING Message", "WARNING"),
        ]
        
        for line, expected_level in test_cases:
            result = parse_log_line(line)
            assert result['level'] == expected_level
    
    def test_parse_invalid_log_line(self):
        """Test parsing an invalid log line returns empty dict."""
        line = "Invalid log line"
        result = parse_log_line(line)
        assert result == {}
    
    def test_parse_empty_line(self):
        """Test parsing an empty line returns empty dict."""
        line = ""
        result = parse_log_line(line)
        assert result == {}
    
    def test_parse_log_line_with_extra_spaces(self):
        """Test parsing a log line with leading/trailing spaces."""
        line = "  2024-01-22 08:30:01 INFO User logged in  "
        result = parse_log_line(line)
        
        assert result['date'] == '2024-01-22'
        assert result['level'] == 'INFO'


class TestLoadLogs:
    """Tests for load_logs function."""
    
    def test_load_logs_from_file(self):
        """Test loading logs from a valid file."""
        content = """2024-01-22 08:30:01 INFO User logged in successfully.
2024-01-22 08:45:23 DEBUG Attempting to connect to the database.
2024-01-22 09:00:45 ERROR Database connection failed.
"""
        with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as f:
            f.write(content)
            temp_file = f.name
        
        try:
            logs = load_logs(temp_file)
            assert len(logs) == 3
            assert logs[0]['level'] == 'INFO'
            assert logs[1]['level'] == 'DEBUG'
            assert logs[2]['level'] == 'ERROR'
        finally:
            os.unlink(temp_file)
    
    def test_load_logs_file_not_found(self):
        """Test that FileNotFoundError is raised for non-existent file."""
        with pytest.raises(FileNotFoundError):
            load_logs("non_existent_file.log")
    
    def test_load_logs_empty_file(self):
        """Test loading logs from an empty file."""
        with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as f:
            temp_file = f.name
        
        try:
            logs = load_logs(temp_file)
            assert logs == []
        finally:
            os.unlink(temp_file)
    
    def test_load_logs_with_invalid_lines(self):
        """Test that invalid lines are skipped."""
        content = """2024-01-22 08:30:01 INFO Valid log line.
Invalid line without proper format
2024-01-22 09:00:45 ERROR Another valid line.
"""
        with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as f:
            f.write(content)
            temp_file = f.name
        
        try:
            logs = load_logs(temp_file)
            assert len(logs) == 2
            assert all(log['level'] in ['INFO', 'ERROR'] for log in logs)
        finally:
            os.unlink(temp_file)


class TestFilterLogsByLevel:
    """Tests for filter_logs_by_level function."""
    
    def test_filter_logs_single_level(self):
        """Test filtering logs by a single level."""
        logs = [
            {'date': '2024-01-22', 'time': '08:30:01', 'level': 'INFO', 'message': 'Message 1'},
            {'date': '2024-01-22', 'time': '08:45:23', 'level': 'ERROR', 'message': 'Message 2'},
            {'date': '2024-01-22', 'time': '09:00:45', 'level': 'INFO', 'message': 'Message 3'},
        ]
        
        filtered = filter_logs_by_level(logs, 'INFO')
        assert len(filtered) == 2
        assert all(log['level'] == 'INFO' for log in filtered)
    
    def test_filter_logs_case_insensitive(self):
        """Test that filtering is case-insensitive."""
        logs = [
            {'level': 'ERROR', 'message': 'Error message'},
            {'level': 'INFO', 'message': 'Info message'},
        ]
        
        filtered_lower = filter_logs_by_level(logs, 'error')
        filtered_upper = filter_logs_by_level(logs, 'ERROR')
        
        assert len(filtered_lower) == 1
        assert len(filtered_upper) == 1
        assert filtered_lower[0]['level'] == 'ERROR'
    
    def test_filter_logs_no_matches(self):
        """Test filtering when no logs match the level."""
        logs = [
            {'level': 'INFO', 'message': 'Message 1'},
            {'level': 'DEBUG', 'message': 'Message 2'},
        ]
        
        filtered = filter_logs_by_level(logs, 'ERROR')
        assert filtered == []
    
    def test_filter_logs_empty_list(self):
        """Test filtering an empty log list."""
        logs = []
        filtered = filter_logs_by_level(logs, 'INFO')
        assert filtered == []


class TestCountLogsByLevel:
    """Tests for count_logs_by_level function."""
    
    def test_count_logs_multiple_levels(self):
        """Test counting logs with multiple levels."""
        logs = [
            {'level': 'INFO', 'message': 'Message 1'},
            {'level': 'ERROR', 'message': 'Message 2'},
            {'level': 'INFO', 'message': 'Message 3'},
            {'level': 'DEBUG', 'message': 'Message 4'},
            {'level': 'ERROR', 'message': 'Message 5'},
            {'level': 'INFO', 'message': 'Message 6'},
        ]
        
        counts = count_logs_by_level(logs)
        assert counts['INFO'] == 3
        assert counts['ERROR'] == 2
        assert counts['DEBUG'] == 1
    
    def test_count_logs_single_level(self):
        """Test counting logs with a single level."""
        logs = [
            {'level': 'INFO', 'message': 'Message 1'},
            {'level': 'INFO', 'message': 'Message 2'},
        ]
        
        counts = count_logs_by_level(logs)
        assert counts == {'INFO': 2}
    
    def test_count_logs_empty_list(self):
        """Test counting an empty log list."""
        logs = []
        counts = count_logs_by_level(logs)
        assert counts == {}
    
    def test_count_logs_example_from_task(self):
        """Test the example from the task description."""
        logs = [
            {'level': 'INFO', 'message': 'User logged in successfully.'},
            {'level': 'DEBUG', 'message': 'Attempting to connect to the database.'},
            {'level': 'ERROR', 'message': 'Database connection failed.'},
            {'level': 'INFO', 'message': 'Data export completed.'},
            {'level': 'WARNING', 'message': 'Disk usage above 80%.'},
            {'level': 'DEBUG', 'message': 'Starting data backup process.'},
            {'level': 'ERROR', 'message': 'Backup process failed.'},
            {'level': 'INFO', 'message': 'User logged out.'},
            {'level': 'DEBUG', 'message': 'Checking system health.'},
            {'level': 'INFO', 'message': 'Scheduled maintenance.'},
        ]
        
        counts = count_logs_by_level(logs)
        assert counts['INFO'] == 4
        assert counts['DEBUG'] == 3
        assert counts['ERROR'] == 2
        assert counts['WARNING'] == 1


class TestDisplayLogCounts:
    """Tests for display_log_counts function."""
    
    def test_display_log_counts_output(self, capsys):
        """Test that display_log_counts produces correct output."""
        counts = {
            'INFO': 4,
            'DEBUG': 3,
            'ERROR': 2,
            'WARNING': 1
        }
        
        display_log_counts(counts)
        captured = capsys.readouterr()
        
        assert 'Рівень логування | Кількість' in captured.out
        assert 'INFO' in captured.out
        assert '4' in captured.out
        assert 'ERROR' in captured.out
        assert '2' in captured.out
    
    def test_display_log_counts_empty(self, capsys):
        """Test displaying counts for an empty dictionary."""
        counts = {}
        
        display_log_counts(counts)
        captured = capsys.readouterr()
        
        assert 'Рівень логування | Кількість' in captured.out


