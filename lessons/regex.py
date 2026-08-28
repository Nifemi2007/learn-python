import re

txt = "The rain in Spain"
x = re.search("in",txt)

print(x.start())


x = re.search(r"\bS\w+", txt)
print(x.span()) 

print(x.string)
print(x.group())