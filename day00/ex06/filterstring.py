import sys as sys
import ft_filter as fil

def main():
    """
    main function using lambda function to test our own ft_filter
    """
    print(fil.ft_filter(lambda a: len(a) >= int(sys.argv[2]), sys.argv[1].split()))
    
if __name__ == "__main__":
    try:
        assert len(sys.argv) == 3, "AssertionError: the arguments are bad"
        assert all(c.isalpha() or c.isspace() for c in sys.argv[1]), "AssertionError: the arguments are bad"
        assert sys.argv[2].isnumeric(), "AssertionError: the arguments are bad"
        main()
    except AssertionError as msg:
        print(msg)