"""
Tests for the assistant bot utility module.
"""

import pytest
from utils.assistant_bot import (
    input_error,
    parse_input,
    add_contact,
    change_contact,
    show_phone,
    show_all
)


class TestInputErrorDecorator:
    """Tests for input_error decorator."""
    
    def test_decorator_handles_value_error(self):
        """Test that decorator catches ValueError and returns appropriate message."""
        @input_error
        def test_func():
            raise ValueError("Some error")
        
        result = test_func()
        assert result == "Enter the argument for the command"
    
    def test_decorator_handles_key_error(self):
        """Test that decorator catches KeyError and returns appropriate message."""
        @input_error
        def test_func():
            raise KeyError("Some error")
        
        result = test_func()
        assert result == "Contact not found."
    
    def test_decorator_handles_index_error(self):
        """Test that decorator catches IndexError and returns appropriate message."""
        @input_error
        def test_func():
            raise IndexError("Some error")
        
        result = test_func()
        assert result == "Enter the argument for the command"
    
    def test_decorator_does_not_interfere_with_normal_operation(self):
        """Test that decorator allows normal function execution."""
        @input_error
        def test_func(value):
            return f"Success: {value}"
        
        result = test_func("test")
        assert result == "Success: test"


class TestParseInput:
    """Tests for parse_input function."""
    
    def test_parse_simple_command(self):
        """Test parsing a simple command without arguments."""
        cmd, args = parse_input("hello")
        assert cmd == "hello"
        assert args == []
    
    def test_parse_command_with_args(self):
        """Test parsing a command with arguments."""
        cmd, args = parse_input("add John 1234567890")
        assert cmd == "add"
        assert args == ["John", "1234567890"]
    
    def test_parse_command_case_insensitive(self):
        """Test that commands are case-insensitive."""
        cmd, args = parse_input("HELLO")
        assert cmd == "hello"
        
        cmd, args = parse_input("Add John 1234567890")
        assert cmd == "add"
    
    def test_parse_command_with_extra_spaces(self):
        """Test parsing a command with extra spaces."""
        cmd, args = parse_input("  hello  ")
        assert cmd == "hello"
    
    def test_parse_empty_input(self):
        """Test parsing empty input."""
        cmd, args = parse_input("")
        assert cmd == ""
        assert args == []


class TestAddContact:
    """Tests for add_contact function."""
    
    def test_add_new_contact(self):
        """Test adding a new contact."""
        contacts = {}
        result = add_contact(["John", "1234567890"], contacts)
        assert result == "Contact added."
        assert contacts["John"] == "1234567890"
    
    def test_add_multiple_contacts(self):
        """Test adding multiple contacts."""
        contacts = {}
        add_contact(["John", "1234567890"], contacts)
        add_contact(["Jane", "0987654321"], contacts)
        assert len(contacts) == 2
        assert contacts["John"] == "1234567890"
        assert contacts["Jane"] == "0987654321"
    
    def test_add_existing_contact_overwrites(self):
        """Test that adding an existing contact overwrites the old one."""
        contacts = {"John": "1234567890"}
        add_contact(["John", "5555555555"], contacts)
        assert contacts["John"] == "5555555555"
    
    def test_add_contact_missing_arguments(self):
        """Test that decorator returns error message when arguments are missing."""
        contacts = {}
        result = add_contact([], contacts)
        assert result == "Enter the argument for the command"
    
    def test_add_contact_only_name(self):
        """Test that decorator returns error message when only name is provided."""
        contacts = {}
        result = add_contact(["John"], contacts)
        assert result == "Enter the argument for the command"


class TestChangeContact:
    """Tests for change_contact function."""
    
    def test_change_existing_contact(self):
        """Test changing an existing contact's phone number."""
        contacts = {"John": "1234567890"}
        result = change_contact(["John", "0987654321"], contacts)
        assert result == "Contact updated."
        assert contacts["John"] == "0987654321"
    
    def test_change_non_existing_contact(self):
        """Test that decorator returns error message when contact doesn't exist."""
        contacts = {}
        result = change_contact(["John", "1234567890"], contacts)
        assert result == "Contact not found."
        assert "John" not in contacts
    
    def test_change_contact_missing_arguments(self):
        """Test that decorator returns error message when arguments are missing."""
        contacts = {"John": "1234567890"}
        result = change_contact([], contacts)
        assert result == "Enter the argument for the command"
    
    def test_change_contact_only_name(self):
        """Test that decorator returns error message when only name is provided."""
        contacts = {"John": "1234567890"}
        result = change_contact(["John"], contacts)
        assert result == "Enter the argument for the command"


class TestShowPhone:
    """Tests for show_phone function."""
    
    def test_show_existing_phone(self):
        """Test showing phone number for an existing contact."""
        contacts = {"John": "1234567890"}
        result = show_phone(["John"], contacts)
        assert result == "1234567890"
    
    def test_show_non_existing_phone(self):
        """Test that decorator returns error message when contact doesn't exist."""
        contacts = {}
        result = show_phone(["John"], contacts)
        assert result == "Contact not found."
    
    def test_show_phone_missing_arguments(self):
        """Test that decorator returns error message when name is not provided."""
        contacts = {"John": "1234567890"}
        result = show_phone([], contacts)
        assert result == "Enter the argument for the command"
    
    def test_show_phone_case_sensitive(self):
        """Test that contact names are case-sensitive."""
        contacts = {"John": "1234567890"}
        result = show_phone(["john"], contacts)
        assert result == "Contact not found."


class TestShowAll:
    """Tests for show_all function."""
    
    def test_show_all_empty(self):
        """Test showing all contacts when there are none."""
        contacts = {}
        result = show_all(contacts)
        assert result == "No contacts stored."
    
    def test_show_all_single_contact(self):
        """Test showing all contacts with one contact."""
        contacts = {"John": "1234567890"}
        result = show_all(contacts)
        assert result == "John: 1234567890"
    
    def test_show_all_multiple_contacts(self):
        """Test showing all contacts with multiple contacts."""
        contacts = {
            "John": "1234567890",
            "Jane": "0987654321"
        }
        result = show_all(contacts)
        assert "John: 1234567890" in result
        assert "Jane: 0987654321" in result
