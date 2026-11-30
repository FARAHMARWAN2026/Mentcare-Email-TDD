def validate_email(email):
if email.count("@") != 1 or " " in email:
return False

name, domain = email.split("@")

return bool(
    name and domain
    and "." in domain
    and not domain.startswith(".")
    and not domain.endswith(".")
)
