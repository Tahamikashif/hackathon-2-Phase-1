#!/usr/bin/env python3
"""
Test script to verify the parser functionality
"""
import sys
import os

print("Starting test...")

# Add the phase-1 directory to the Python path
phase1_dir = os.path.dirname(os.path.abspath(__file__))
if phase1_dir not in sys.path:
    sys.path.insert(0, phase1_dir)

print("Importing parser...")
from src.cli.parser import TodoParser

def test_parser():
    parser = TodoParser()

    # Test cases that were causing issues
    test_cases = [
        'add "Buy milk" "From store"',
        'add Hello World',
        'list',
        'complete 1',
        'delete 1',
        'help',
        'exit'
    ]

    print("Testing parser functionality:")
    for case in test_cases:
        print(f"Testing: {case}")
        result = parser.parse_command(case)
        print(f"Result: {result}")
        print("-" * 40)

if __name__ == "__main__":
    print("Calling test_parser function...")
    test_parser()
    print("Test completed.")