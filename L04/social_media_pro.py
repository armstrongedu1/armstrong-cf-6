import re

text = input()
pattern = r'#\w+'

data = re.findall(pattern, text)

for i in data:
    print(i)
