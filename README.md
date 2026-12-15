# Longest Valid Parentheses

## Problem

Given a string containing only `(` and `)`, find the length of its longest contiguous substring that is a well-formed parentheses sequence.

## Algorithm

The solution scans the string once while storing indices in a stack. It starts with `-1` as a boundary index. An opening parenthesis adds its index to the stack. A closing parenthesis removes the latest opening index; if no matching opening remains, its index becomes the new boundary. Otherwise, the current valid substring length is the current index minus the boundary at the top of the stack.

## Complexity

- **Time:** O(n), where n is the length of the string.
- **Space:** O(n) in the worst case for the stack.

## Run

Requires Python 3. Run the program and enter a string of parentheses when prompted:

```bash
python3 longest_valid_parentheses.py
```

Press Enter on an empty line to test the empty string.

## Tests

Run the included tests with Python's standard-library `unittest` module:

```bash
python3 -m unittest -v
```

The tests cover empty input, nested and consecutive valid parentheses, and unmatched parentheses. Expected examples include:

| Input | Output |
| --- | ---: |
| `(()` | 2 |
| `)()())` | 4 |
| `` (empty string) | 0 |
| `()(())` | 6 |
| `(((` | 0 |
