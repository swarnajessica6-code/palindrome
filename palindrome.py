import sys

def is_palindrome(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python palindrome.py <string>")
        sys.exit(1)

    text = sys.argv[1]

    if is_palindrome(text):
        print("The given string is a Palindrome")
    else:
        print("The given string is NOT a Palindrome")
