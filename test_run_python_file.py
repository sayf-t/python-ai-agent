from functions.run_python_file import run_python_file

def print_run_python_file_test(title, working_directory, file_path, args=None):
    print(f"{title}:")
    if args is not None:
        result = run_python_file(working_directory, file_path, args)
    else:
        result = run_python_file(working_directory, file_path)
    print(result)
    print()

if __name__ == "__main__":
    print_run_python_file_test(
        'run_python_file("calculator", "main.py")',
        "calculator",
        "main.py"
    )

    print_run_python_file_test(
        'run_python_file("calculator", "main.py", ["3 + 5"])',
        "calculator",
        "main.py",
        ["3 + 5"]
    )

    print_run_python_file_test(
        'run_python_file("calculator", "tests.py")',
        "calculator",
        "tests.py"
    )

    print_run_python_file_test(
        'run_python_file("calculator", "../main.py")',
        "calculator",
        "../main.py"
    )

    print_run_python_file_test(
        'run_python_file("calculator", "nonexistent.py")',
        "calculator",
        "nonexistent.py"
    )

    print_run_python_file_test(
        'run_python_file("calculator", "lorem.txt")',
        "calculator",
        "lorem.txt"
    )

