from pathlib import Path
from typing import Union
from stats import count_words, count_characters, sort_characters
import sys


def get_book_text(filepath: Union[str, Path]) -> str:
    """Return the entire file contents as a string."""
    path = Path(filepath)
    # encoding='utf-8' handles common accented characters correctly
    with path.open("r", encoding="utf-8") as f:
        return f.read()


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    text = get_book_text(book_path)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")

    num_words = count_words(text)
    print(f"Found {num_words} total words")

    print("--------- Character Count -------")

    char_counts = count_characters(text)
    sorted_chars = sort_characters(char_counts)

    for item in sorted_chars:
        # print("item:", item)
        char = item["char"]
        num = item["num"]
        if char.isalpha():  # type: ignore
            print(f"{char}: {num}")

    print("============= END ===============")


if __name__ == "__main__":
    main()
