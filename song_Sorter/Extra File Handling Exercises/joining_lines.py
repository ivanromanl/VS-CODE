"""Read a text file and save its content on a single line."""


def read_lines(file_path):
    """Read the file and remove the line endings."""
    lines = []

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            lines.append(line.rstrip("\r\n"))

    return lines


def join_lines(lines):
    """Join the lines with a space between them."""
    return " ".join(lines)


def save_text(file_path, text):
    """Write the text to a file."""
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(text)


def main():
    """Ask for file paths, then read, join, and save the text."""
    input_path = input("Enter the original text file path: ")
    output_path = input("Enter the new text file path: ")

    try:
        lines = read_lines(input_path)
        text = join_lines(lines)
        save_text(output_path, text)
    except FileNotFoundError as error:
        print(f"A file or folder was not found: {error}")
    except UnicodeDecodeError:
        print("The input file must be saved with UTF-8 encoding.")
    except OSError as error:
        print(f"Could not read or write the files: {error}")
    else:
        print(f"Text saved successfully in {output_path}.")


if __name__ == "__main__":
    main()
