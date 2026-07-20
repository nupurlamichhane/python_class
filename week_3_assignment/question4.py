passwords = ["hello", "Hello123", "H3ll0@World", "12345678", "MyP@ss!"]
special_chars = "!@#$%^&*"

for password in passwords:
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    for char in password:
        if char.isupper():
            has_upper = True
        if char.islower():
            has_lower = True
        if char.isdigit():
            has_digit = True
        if char in special_chars:
            has_special = True

    missing = []

    if len(password) < 8:
        missing.append("at least 8 characters")
    if has_upper == False:
        missing.append("an uppercase letter")
    if has_lower == False:
        missing.append("a lowercase letter")
    if has_digit == False:
        missing.append("a digit")
    if has_special == False:
        missing.append("a special character (!@#$%^&*)")

    if len(missing) == 0:
        print(f"'{password}' -> Strong password.")
    else:
        print(f"'{password}' -> Weak password. Missing: {', '.join(missing)}.")