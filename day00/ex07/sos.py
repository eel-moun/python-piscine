import sys as sys

def main():
    """
    small morse code script
    """
    morseCode = { " ": "/ ", 'A':'.-', 'B':'-...',
                    'C':'-.-.', 'D':'-..', 'E':'.',
                    'F':'..-.', 'G':'--.', 'H':'....',
                    'I':'..', 'J':'.---', 'K':'-.-',
                    'L':'.-..', 'M':'--', 'N':'-.',
                    'O':'---', 'P':'.--.', 'Q':'--.-',
                    'R':'.-.', 'S':'...', 'T':'-',
                    'U':'..-', 'V':'...-', 'W':'.--',
                    'X':'-..-', 'Y':'-.--', 'Z':'--..',
                    '1':'.----', '2':'..---', '3':'...--',
                    '4':'....-', '5':'.....', '6':'-....',
                    '7':'--...', '8':'---..', '9':'----.',
                    '0':'-----'}
    new_str = sys.argv[1].upper()
    str = []
    for c in new_str:
        if c in morseCode:
            str.append(morseCode[c])
        else :
            raise AssertionError("AssertionError: the arguments are bad")
    print(' '.join(str))

if __name__ == '__main__':
    try :
        assert len(sys.argv) == 2, "AssertionError: the arguments are bad"
        main()
    except AssertionError as m:
        print(m)