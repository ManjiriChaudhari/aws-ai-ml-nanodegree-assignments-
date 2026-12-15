# Task 1: Read a File and Handle Errors

try:
    with open("sample.txt", "r") as file:
        print("Content of sample.txt:")
        for line in file:
            print(line.strip())
except FileNotFoundError:
    print("Error: sample.txt does not exist.")
