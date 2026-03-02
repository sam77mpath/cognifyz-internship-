def is_palindrome(s):
    cleaned = s.replace(" ", "").lower()
    return cleaned == cleaned[::-1]

text = input("Enter a word or phrase: ")
if is_palindrome(text):
    print(f"'{text}' IS a palindrome!")
else:
    print(f"'{text}' is NOT a palindrome.")
    