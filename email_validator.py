def validate_email(email):
if email.count("@") != 1:
return False

if " " in email:
    return False

name, domain = email.split("@")

if not name or not domain:
    return False

if "." not in domain:
    return False

if domain.startswith(".") or domain.endswith("."):
    return False

return True
