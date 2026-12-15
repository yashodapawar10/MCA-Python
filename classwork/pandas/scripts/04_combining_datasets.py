import pandas as pd

# Create the first student group
group1 = pd.DataFrame({
    "Name": ["Swara", "Bharat"],
    "Marks": [85, 78]
})

# Create the second student group
group2 = pd.DataFrame({
    "Name": ["Charu", "Dev"],
    "Marks": [65, 95]
})

# Combine rows using concat()
combined = pd.concat([group1, group2], ignore_index=True)

print("Combined student dataset:")
print(combined)

# Create student details dataset
students = pd.DataFrame({
    "Rno": [101, 102, 103],
    "Name": ["Ashish", "Charu", "Tara"]
})

# Create student marks dataset
marks = pd.DataFrame({
    "Rno": [101, 102, 103],
    "Python": [78, 65, 85],
    "DSA": [87, 65, 85],
    "ADBMS": [85, 86, 96],
    "NT": [74, 64, 90]
})

# Combine datasets using the common column Rno
result = pd.merge(students, marks, on="Rno")

print("\nMerged student and marks dataset:")
print(result)
