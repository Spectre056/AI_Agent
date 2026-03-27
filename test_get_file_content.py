import os
from functions.get_file_content import get_file_content

def test_get_file_content():
    print('get_file_content("calculator", "lorem.txt"):')
    result = get_file_content("calculator", "lorem.txt")
    print(f"  Length: {len(result)} characters")

    expected_msg = f'[...File "lorem.txt" truncated at {10000} characters]'
    if result.endswith(expected_msg):
        print(f"  Result: Properly truncated with expected message.")
    else:
        print(f"  Result: Truncation message NOT found or incorrect.")
    print()

    # 2. Test main.py
    print('get_file_content("calculator", "main.py"):')
    print(f"  Result:\n{get_file_content('calculator', 'main.py')}")
    print()

    # 3. Test pkg/calculator.py
    print('get_file_content("calculator", "pkg/calculator.py"):')
    print(f"  Result:\n{get_file_content('calculator', 'pkg/calculator.py')}")
    print()

    # 4. Test outside directory (/bin/cat)
    print('get_file_content("calculator", "/bin/cat"):')
    # Note: Use f-string with indentation for error alignment
    print(f"  Result:\n    {get_file_content('calculator', '/bin/cat')}")
    print()

    # 5. Test non-existent file
    print('get_file_content("calculator", "pkg/does_not_exist.py"):')
    print(f"  Result:\n    {get_file_content('calculator', 'pkg/does_not_exist.py')}")

if __name__ == "__main__":
    test_get_file_content()
