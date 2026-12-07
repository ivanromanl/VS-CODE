"""Append a line of text to a file."""


def append_line(file_path, new_line):
    """Append the given text followed by a newline to a file."""
    with open(file_path, "a", encoding="utf-8") as file:
        file.write(new_line + "\n")


def main():
    """Ask for the file path and text, then append the text."""
    file_path = input("Enter the text file path: ")
    new_line = input("Enter a line of text: ")

    append_line(file_path, new_line)

    print("The text was added to the end of the file.")


if __name__ == "__main__":
    main()
