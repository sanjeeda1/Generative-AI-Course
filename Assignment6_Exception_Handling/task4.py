filename = input("Enter filename: ")
try:
    with open(filename, "r") as file:
        for i in range(3):
            line = file.readline()
            if not line:
                break
            print(line.strip())
except FileNotFoundError:
    print("Error: File not found.")
except PermissionError:
    print("Error: Permission denied.")
finally:
    print("File operation attempted.")
