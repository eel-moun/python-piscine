import sys

def main():
    try:
        if len(sys.argv) == 2:
            try:
                value = int(sys.argv[1])
                if value % 2 == 0:
                    print("I'm Even.")
                else :
                    print("I'm Odd.")
            except :
                raise AssertionError("argument is not an integer")
        elif len(sys.argv) > 2:
            raise AssertionError("more than one argument is provided")
    except AssertionError as e:
        print(f"{type(e).__name__}: {e}")
    return


main()