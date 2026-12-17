"""Write the pillow's alibi for a late morning — treating 'five more minutes' as a legally binding cuddle contract — to /output/entry.txt."""

import os

ENTRY = "In my defense, you said 'five more minutes' and I took it as a legally binding cuddle contract with no expiry date."


def main(output_path="/output/entry.txt"):
    assert ENTRY.strip(), "entry must not be empty"
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
