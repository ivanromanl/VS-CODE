"""Read song names and save them in alphabetical order."""

from pathlib import Path


def read_songs(file_path):
    """Read song names from the file one line at a time."""
    songs = []

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            song = line.rstrip("\r\n")
            songs.append(song)

    return songs


def sort_songs(songs):
    """Return the songs sorted without distinguishing letter case."""
    return sorted(songs, key=str.lower)


def save_songs(file_path, songs):
    """Write each song name on a separate line."""
    with open(file_path, "w", encoding="utf-8") as file:
        for song in songs:
            file.write(song + "\n")


def main():
    """Read, sort, and save the song names."""
    folder = Path(__file__).resolve().parent
    input_path = folder / "songs.txt"
    output_path = folder / "sorted_songs.txt"

    try:
        songs = read_songs(input_path)
        ordered_songs = sort_songs(songs)
        save_songs(output_path, ordered_songs)
    except FileNotFoundError:
        print("The file songs.txt was not found.")
    except UnicodeDecodeError:
        print("The input file must be saved with UTF-8 encoding.")
    except OSError as error:
        print(f"Could not read or write the files: {error}")
    else:
        print("Songs saved successfully in sorted_songs.txt.")

if __name__ == "__main__":
    main()
