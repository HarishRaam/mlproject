def is_palindrome(s):
    return s == s[::-1]

# Test the function
if __name__ == '__main__':
    test_string = input('Enter a string: ')
    if is_palindrome(test_string):
        print(f'"{test_string}" is a palindrome.')
    else:
        print(f'"{test_string}" is not a palindrome.')