"""
Contact management utility functions.

This module provides functions for managing a simple contact book,
including parsing input, adding, updating, and retrieving contacts.
Uses decorators for error handling.
"""


def input_error(func):
    """
    Decorator for handling input errors in bot command functions.
    
    This decorator catches common exceptions (ValueError, KeyError, IndexError)
    and returns user-friendly error messages instead of raising exceptions.
    
    Args:
        func: The function to decorate
        
    Returns:
        function: Wrapped function with error handling
        
    Example:
        @input_error
        def add_contact(args, contacts):
            name, phone = args
            contacts[name] = phone
            return "Contact added."
    """
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Enter the argument for the command"
        except KeyError:
            return "Contact not found."
        except IndexError:
            return "Enter the argument for the command"
    
    return inner


def parse_input(user_input):
    """
    Parse user input into command and arguments.
    
    Args:
        user_input (str): The raw input string from the user
        
    Returns:
        tuple: A tuple containing the command (str) and arguments (list)
        
    Example:
        >>> parse_input("add John 1234567890")
        ('add', ['John', '1234567890'])
    """
    parts = user_input.split()
    if not parts:
        return "", []
    
    cmd = parts[0].strip().lower()
    args = parts[1:] if len(parts) > 1 else []
    
    return cmd, args


@input_error
def add_contact(args, contacts):
    """
    Add a new contact to the contacts dictionary.
    
    Args:
        args (list): List containing [name, phone]
        contacts (dict): Dictionary of contacts
        
    Returns:
        str: Success message or error message from decorator
        
    Raises:
        ValueError: If required arguments are missing (handled by decorator)
        IndexError: If args list is too short (handled by decorator)
        
    Example:
        >>> contacts = {}
        >>> add_contact(['John', '1234567890'], contacts)
        'Contact added.'
    """
    name, phone = args[0], args[1]
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args, contacts):
    """
    Update an existing contact's phone number.
    
    Args:
        args (list): List containing [name, new_phone]
        contacts (dict): Dictionary of contacts
        
    Returns:
        str: Success message or error message from decorator
        
    Raises:
        ValueError: If required arguments are missing (handled by decorator)
        KeyError: If contact is not found (handled by decorator)
        IndexError: If args list is too short (handled by decorator)
        
    Example:
        >>> contacts = {'John': '1234567890'}
        >>> change_contact(['John', '0987654321'], contacts)
        'Contact updated.'
    """
    name, phone = args[0], args[1]
    if name not in contacts:
        raise KeyError(f"Contact '{name}' not found.")
    
    contacts[name] = phone
    return "Contact updated."


@input_error
def show_phone(args, contacts):
    """
    Display the phone number for a specific contact.
    
    Args:
        args (list): List containing [name]
        contacts (dict): Dictionary of contacts
        
    Returns:
        str: Phone number or error message from decorator
        
    Raises:
        KeyError: If contact is not found (handled by decorator)
        IndexError: If args list is empty (handled by decorator)
        
    Example:
        >>> contacts = {'John': '1234567890'}
        >>> show_phone(['John'], contacts)
        '1234567890'
    """
    name = args[0]
    if name not in contacts:
        raise KeyError(f"Contact '{name}' not found.")
    
    return contacts[name]


def show_all(contacts):
    """
    Display all stored contacts with their phone numbers.
    
    Args:
        contacts (dict): Dictionary of contacts
        
    Returns:
        str: Formatted string with all contacts or message if no contacts exist
        
    Example:
        >>> contacts = {'John': '1234567890', 'Jane': '0987654321'}
        >>> print(show_all(contacts))
        John: 1234567890
        Jane: 0987654321
    """
    if not contacts:
        return "No contacts stored."
    
    result = []
    for name, phone in contacts.items():
        result.append(f"{name}: {phone}")
    return "\n".join(result)


