# Has min 8 characters
# Has atleast one upper and one lower case
# Has symbol
# Has numbers



def check_password(password):
    has_upper = False
    has_lower = False
    has_symbol = False
    has_number = False

    for char in password:
        if char.isupper():
            has_upper = True
        if char.islower():
            has_lower = True
        if not char.isalnum():
            has_symbol = True
        if char.isdigit():
            has_number = True

    is_valid = (has_upper and
            has_lower and
            has_symbol and
            has_number and 
            len(password) >= 8
            )

    return is_valid

password = input("Enter your password: ")
if check_password(password):
    print("Password is valid!")
else:
    print("Password requirements not met!")
