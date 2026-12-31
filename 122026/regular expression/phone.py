import re
infile=open('./A.text')
print(re.findall('91\\s[6-9]\\d{9}',infile.read()))