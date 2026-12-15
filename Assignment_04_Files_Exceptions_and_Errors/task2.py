# Task 2: Write and Append Data to a File

# Take user input
data = input("Enter some data to write to output.txt: ")

# Write data to output.txt
with open("output.txt", "w") as file:
    file.write(data + "\n")

# Append additional data
additional_data = "This line is appended."
with open("output.txt", "a") as file:
    file.write(additional_data + "\n")

# Read and display final content
print("\nFinal content of output.txt:")
with open("output.txt", "r") as file:
    for line in file:
        print(line.strip())
