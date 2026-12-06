import re

number = str(input())
pattern = r"00"

if re.match(pattern, number):
    number = re.sub(pattern, '+', number, 1)

print(number)
