import re

password = input()

pattern = r"[A-Z]+.*[0-9]+|[0-9]+.*[A-Z]+"

if re.search(pattern, password):
    print("Password created")
else:
    print("Wrong format")
