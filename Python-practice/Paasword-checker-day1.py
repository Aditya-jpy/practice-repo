def check_password_strength(password):
    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_special = any(not char.isalnum() for char in password)
    is_long_enough = len(password) >= 8

    score = sum([has_upper, has_lower, has_digit, has_special, is_long_enough])

    if score == 5:
        return "Strong Password"
    elif score >= 3:
        return "Medium Password"
    else:
        return "Weak Password"

# Test cases
passwords = ["abc123", "Python2026", "P@ssw0rd!26"]
for pwd in passwords:
    print(f"{pwd}: {check_password_strength(pwd)}")

