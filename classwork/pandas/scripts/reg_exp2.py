
import re

text="100 USD,200 INR, 300 USD"
pattern=r"\d+(?=USD)"
print(re.findall(pattern ,text))