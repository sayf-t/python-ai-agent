from functions.get_file_content import get_file_content
from config import MAX_CHARS

def test_lorem_truncation():
    content = get_file_content("calculator", "lorem.txt")
    truncated_msg = f'[...File "lorem.txt" truncated at {MAX_CHARS} characters]'
    # Check if truncation string is present
    if truncated_msg in content:
        print("lorem.txt truncation test: PASS")
    else:
        print("lorem.txt truncation test: FAIL")
    # Do NOT print full content, but confirm its properties
    print(f"Content length: {len(content)}")
    print(f"Truncation message present: {'Yes' if truncated_msg in content else 'No'}")
    print()

def print_file_content_test(title, working_directory, file_path):
    print(f"{title}:")
    result = get_file_content(working_directory, file_path)
    # Print full content so test runner can check for expected strings
    # But truncate display for lorem.txt to avoid printing huge file
    if file_path == "lorem.txt" and isinstance(result, str) and len(result) > 500:
        print(result[:500] + " ...[truncated for display]")
    else:
        print(result)
    print()

if __name__ == "__main__":
    test_lorem_truncation()

    print_file_content_test(
        'Content of "main.py"',
        "calculator",
        "main.py"
    )

    print_file_content_test(
        'Content of "pkg/calculator.py"',
        "calculator",
        "pkg/calculator.py"
    )

    print_file_content_test(
        'Error for "/bin/cat"',
        "calculator",
        "/bin/cat"
    )

    print_file_content_test(
        'Error for missing file "pkg/does_not_exist.py"',
        "calculator",
        "pkg/does_not_exist.py"
    )
