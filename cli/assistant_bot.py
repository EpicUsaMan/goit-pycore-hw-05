"""
Console bot assistant for managing contacts.

This module implements a simple CLI bot that can store names and phone numbers,
search for phone numbers by name, update phone numbers, and display all stored contacts.
"""

import sys
from pathlib import Path

# Add parent directory to sys.path to allow imports from utils
sys.path.insert(0, str(Path(__file__).parent.parent))

from utils.assistant_bot import (
    parse_input,
    add_contact,
    change_contact,
    show_phone,
    show_all
)


def main():
    """
    Main function that manages the bot's request-response loop.
    
    This function handles all user interaction, including input and output,
    and coordinates the execution of command handler functions.
    Error handling is now done by the @input_error decorator in command functions.
    """
    contacts = {}
    print("Welcome to the assistant bot!")
    
    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)
        
        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
