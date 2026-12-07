"""Count the total number of words in a text file."""


def count_words(file_path):
    """Read a text file and return its total word count."""
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    words = text.split()
    return len(words)


def main():
    """Ask for a file path and display the total word count."""
    file_path = input("Enter the text file path: ")

    word_count = count_words(file_path)

    print(f"This file contains {word_count} words.")


if __name__ == "__main__":
    main()
