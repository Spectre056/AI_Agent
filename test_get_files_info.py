import os
from functions.get_files_info import get_files_info

def test_get_files_info():
    # Test case 1: Current directory
    print('get_files_info("calculator", "."):')
    print("\nResult for current directory:")
    print(get_files_info("calculator", "."))
    print()

    # Test case 2: 'pkg' directory
    print('get_files_info("calculator", "pkg"):')
    print("\nResult for 'pkg' directory:")
    print(get_files_info("calculator", "pkg"))
    print()

    # Test case 3: Outside directory (/bin)
    print('get_files_info("calculator", "/bin"):')
    print("\nResult for '/bin' directory:")
    print(f"    {get_files_info('calculator', '/bin')}")
    print()

    # Test case 4: Parent directory (../)
    print('get_files_info("calculator", "../"):')
    print("\nResult for '../' directory:")
    print(f"    {get_files_info('calculator', '../')}")

if __name__ == "__main__":
    test_get_files_info()

