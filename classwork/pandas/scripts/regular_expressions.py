import re
text="My contact number is 1234567890"
result=re.findall(r'\d+', text)
print(result)

#metacharacters and their usage

#1.basic character matching 
import re
text="Python is powerful"

print(re.findall("Python", text))
print(re.findall("Power", text))


#2.understanding repetition operators
text="a aa aaa aaaa b ab abb"
print(re.findall(r'a*',text))
print(re.findall(r'a+',text))
print(re.findall(r'a?',text))

#4.character classes
text="Python123 Java456 C++"
print(re.findall(r'[A-Z]',text))
print(re.findall(r'[0-9]',text))
print(re.findall(r'[A-Za-z]',text))

#5.grouping and alteration
text="I like Python and Java"
pattern=r"Python|Java|I"
print(re.findall(pattern,text))

#Grouping example
text="2025-12-16"
pattern=r"(\d{4})-(\d{2})-(\d{2})"
result=re.search(pattern,text)

if result:
    print(result.group(0))
    print(result.group(1))
    print(result.group(2))
    print(result.group(3))

#common patterns and techniques

#technique 1:Word boundaries
text="cat category scatter cat"
print(re.findall(r'\bcat\b',text))
#this matches the complete word cat,not category or scatter.

#technique 2:greedy and non greedy matching

text="<p>Hello</p><p>World</p>"
print(re.findall(r'<.*>',text))
print(re.findall(r'<.*?>',text))

#technique 3 case-insensitive matching
text="Python PYTHON python"
print(re.findall(r'python',text,re.IGNORECASE))

#----------------------------------------------------------------------------

text="Python is easy.Python is powerful."
#Search
print(re.search(r'Python',text))
#Find all
print(re.findall(r'Python',text))
#Replace
print(re.sub(r'Python','Java',text))
#split
print(re.split(r'\s+',text))