"""Convert each of a text file to uppercase."""

input_path = input("Enter the original text file path: ")
output_path = input("Enter the new text file path: ")

with open(input_path, "r", encoding="utf-8") as input_file:
    with open(output_path, "w", encoding="utf-8") as output_file:
        for line in input_file:
            output_file.write(line.upper())

print("The uppercase file was created successfully.")
