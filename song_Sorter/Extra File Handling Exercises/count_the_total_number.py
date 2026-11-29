"""Count the total number of words ina text file."""

file_path = input("Enter the text file path: ")

with open(file_path, "r", encoding="utf-8")as file:
    text = file.read()

words = text.split()
word_count = len(words)

print(f"this file contains {word_count} words.")
