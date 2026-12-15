def longest_valid_parentheses(s: str) -> int:
    """Return the length of the longest well-formed parentheses substring."""
    indices = [-1]
    longest = 0

    for index, character in enumerate(s):
        if character == "(":
            indices.append(index)
        else:
            indices.pop()
            if not indices:
                indices.append(index)
            else:
                longest = max(longest, index - indices[-1])

    return longest


def main() -> None:
    parentheses = input("Enter a parentheses string: ")
    print(longest_valid_parentheses(parentheses))


if __name__ == "__main__":
    main()
