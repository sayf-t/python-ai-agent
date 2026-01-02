from functions.get_files_info import get_files_info

print("get_files_info(\"calculator\", \".\"):")
result1 = get_files_info("calculator", ".")
if result1.startswith("Error:"):
    print(f"    {result1}")
else:
    print("Result for current directory:")
    for line in result1.split("\n"):
        print(f"    {line}")

print("\nget_files_info(\"calculator\", \"pkg\"):")
result2 = get_files_info("calculator", "pkg")
if result2.startswith("Error:"):
    print(f"    {result2}")
else:
    print("Result for 'pkg' directory:")
    for line in result2.split("\n"):
        print(f"    {line}")

print("\nget_files_info(\"calculator\", \"/bin\"):")
result3 = get_files_info("calculator", "/bin")
print(f"    {result3}")

print("\nget_files_info(\"calculator\", \"../\"):")
result4 = get_files_info("calculator", "../")
print(f"    {result4}")
