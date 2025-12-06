import sys
import string


def countStrAtributes(str: str):
    """
    A small function responsable for counting a string attributes
    (spaces ,uppecases, lowercases ...)
    try it for yourself
    """
    atributes = {}
    atributes["upper letters"] = 0
    atributes["lower letters"] = 0
    atributes["punctuation marks"] = 0
    atributes["spaces"] = 0
    atributes["digits"] = 0

    for c in str:
        if c.isupper():
            atributes["upper letters"] += 1
        elif c.islower():
            atributes["lower letters"] += 1
        elif c.isspace():
            atributes["spaces"] += 1
        elif c.isdigit():
            atributes["digits"] += 1
        elif c in string.punctuation:
            atributes["punctuation marks"] += 1

    return atributes


def main():
    """
    this is the main function responsable for error handling
    and everything else.
    """
    try:
        str = ""
        if len(sys.argv) == 2:
            str = sys.argv[1]
        elif len(sys.argv) == 1:
            str = input("What is the text to count?\n")
        else:
            raise AssertionError("More than 1 argument was given")
        attributes = countStrAtributes(str)
        print(f"The text contains {len(str)} characters:")
        for key, value in attributes.items():
            print(value, key)

    except AssertionError as e:
        print(f"{type(e).__name__}: {e}")


if __name__ == "__main__":
    main()
