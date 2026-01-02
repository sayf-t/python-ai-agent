import os
from functions.write_file import write_file

def test_write_file():
    # Clean up if file exists
    test_file = os.path.join("calculator", "test.txt")
    if os.path.exists(test_file):
        os.remove(test_file)
    result = write_file("calculator", "test.txt", "Hello, world!")
    assert result == "Successfully wrote to \"test.txt\" (13 characters written)"

def test_write_file_error():
    # Test writing outside the working directory
    result = write_file("calculator", "/tmp/temp.txt", "Hello, world!")
    assert result == "Error: Cannot write to \"/tmp/temp.txt\" as it is outside the permitted working directory"

def test_write_file_error_directory():
    # Test writing to a path that is a directory
    result = write_file("calculator", "pkg", "Hello, world!")
    assert result == "Error: Cannot write to \"pkg\" as it is a directory"

def test_write_file_cases():
    # Clean up files if they exist
    lorem_file = os.path.join("calculator", "lorem.txt")
    morelorem_file = os.path.join("calculator", "pkg", "morelorem.txt")
    if os.path.exists(lorem_file):
        os.remove(lorem_file)
    if os.path.exists(morelorem_file):
        os.remove(morelorem_file)
    
    # Test case 1
    result1 = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print(f'write_file("calculator", "lorem.txt", ...):\n  {result1}\n')

    # Test case 2
    result2 = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print(f'write_file("calculator", "pkg/morelorem.txt", ...):\n  {result2}\n')

    # Test case 3
    result3 = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print(f'write_file("calculator", "/tmp/temp.txt", ...):\n  {result3}\n')

if __name__ == "__main__":
    test_write_file()
    test_write_file_error()
    test_write_file_error_directory()
    test_write_file_cases()