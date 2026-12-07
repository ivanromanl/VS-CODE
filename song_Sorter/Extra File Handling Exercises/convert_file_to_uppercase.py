"""Convert each line of a text file to uppercase."""


def convert_to_uppercase(input_path, output_path):
    """Read each line and write its uppercase version to another file."""
    with open(input_path, "r", encoding="utf-8") as input_file:
        with open(output_path, "w", encoding="utf-8") as output_file:
            for line in input_file:
                output_file.write(line.upper())


def main():
    """Ask for the file paths and run the uppercase conversion."""
    input_path = input("Enter the original text file path: ")
    output_path = input("Enter the new text file path: ")

    convert_to_uppercase(input_path, output_path)

    print("The uppercase file was created successfully.")


if __name__ == "__main__":
    main()
