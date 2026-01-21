import validators

email = "test@example.com"

if validators.email(email):
    print("Valid email")
else:
    print("Invalid email")