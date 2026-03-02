import re

def validate_email(email):
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    if re.match(pattern, email):
        print(f"'{email}' is a VALID email address.")
    else:
        print(f"'{email}' is NOT a valid email address.")

email = input("Enter an email address: ")
validate_email(email)