def count_words(text: str) -> int:
    num_words = text.split()
    return len(num_words)


def count_characters(text: str) -> dict[str, int]:
    result: dict[str, int] = {}

    for char in text.lower():
        if char in result:
            result[char] += 1
        else:
            result[char] = 1

    return result


def sort_on(item):
    return item["num"]


def sort_characters(char_dict: dict[str, int]) -> list[dict[str, int]]:
    # Step 1: Convert dict → list of {"char": ..., "num": ...}
    sorted_list = []
    for char, count in char_dict.items():
        sorted_list.append({"char": char, "num": count})

    # Step 2: Sort the list in place by "num" descending
    sorted_list.sort(reverse=True, key=sort_on)

    return sorted_list
