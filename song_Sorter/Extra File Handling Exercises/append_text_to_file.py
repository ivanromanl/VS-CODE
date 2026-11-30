"""Append a line of text a file"""

file_path = input("Enter the text file path: ")
new_line = input("Enter a line of text: ")

with open(file_path, "a", encoding="utf-8") as file:
    file.write(new_line + "\n")

print("The text was added to the end of the file")
