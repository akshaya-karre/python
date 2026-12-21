def is_valid_email(email):
    email = email.strip()

    return (
        "@" in email
        and "." in email.split("@")[-1]
        and " " not in email
    )