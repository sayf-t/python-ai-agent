from functions.get_files_info import get_files_info

def print_result(title, result):
    print(title)
    if result == "":
        print("  <empty directory>")
    elif "\n" in result:
        for line in result.split("\n"):
            print("  " + line)
    else:
        print("    " + result)
    print()  # extra newline for separation

if __name__ == "__main__":
    res1 = get_files_info("calculator", ".")
    print("Result for current directory:\n")
    if res1 == "":
        print("  <empty directory>")
    elif "\n" in res1:
        for line in res1.split("\n"):
            print("  " + line)
    else:
        print("  " + res1)
    print()

    res2 = get_files_info("calculator", "pkg")
    print("Result for 'pkg' directory:\n")
    if res2 == "":
        print("  <empty directory>")
    elif "\n" in res2:
        for line in res2.split("\n"):
            print("  " + line)
    else:
        print("  " + res2)
    print()

    res3 = get_files_info("calculator", "/bin")
    print("Result for '/bin' directory:\n")
    if res3 == "":
        print("  <empty directory>")
    elif "\n" in res3:
        for line in res3.split("\n"):
            print("  " + line)
    else:
        print("  " + res3)
    print()

    res4 = get_files_info("calculator", "../")
    print("Result for '../' directory:\n")
    if res4 == "":
        print("  <empty directory>")
    elif "\n" in res4:
        for line in res4.split("\n"):
            print("  " + line)
    else:
        print("  " + res4)
    print()
