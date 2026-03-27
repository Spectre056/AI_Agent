import os
from functions.run_python_file import run_python_file

def test_run_python_file():
    # Test 1: main.py (No args - Usage instructions)
    print('run_python_file("calculator", "main.py"):')
    print(f"Result:\n{run_python_file('calculator', 'main.py')}")
    print("-" * 40)

    # Test 2: main.py with args (Calculation)
    print('run_python_file("calculator", "main.py", ["3 + 5"]):')
    print(f"Result:\n{run_python_file('calculator', 'main.py', ['3 + 5'])}")
    print("-" * 40)

    # Test 3: tests.py (Run unit tests)
    print('run_python_file("calculator", "tests.py"):')
    print(f"Result:\n{run_python_file('calculator', 'tests.py')}")
    print("-" * 40)

    # Test 4: Outside directory (../main.py)
    print('run_python_file("calculator", "../main.py"):')
    print(f"Result:\n    {run_python_file('calculator', '../main.py')}")
    print("-" * 40)

    # Test 5: Non-existent file
    print('run_python_file("calculator", "nonexistent.py"):')
    print(f"Result:\n    {run_python_file('calculator', 'nonexistent.py')}")
    print("-" * 40)

    # Test 6: Not a Python file (lorem.txt)
    print('run_python_file("calculator", "lorem.txt"):')
    print(f"Result:\n    {run_python_file('calculator', 'lorem.txt')}")

if __name__ == "__main__":
    test_run_python_file()