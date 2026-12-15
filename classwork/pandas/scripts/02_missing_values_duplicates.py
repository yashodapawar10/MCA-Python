import pandas as pd

# Create a sample student dataset
data = {
    "Name": ["Rohan", "Harshita", "Chitra", "Rohan", "Ameya", "Chitra"],
    "Marks": [85, 75, 74, 85, 91, 74],
    "Attendance": [72, 56, None, 85, 72, None]
}

df = pd.DataFrame(data)

print("Original dataset:")
print(df)

# Identify missing values
print("\nMissing values:")
print(df.isnull())

# Count missing values in each column
print("\nMissing value count:")
print(df.isnull().sum())

# Remove rows containing missing values
clean_df = df.dropna()
print("\nDataset after removing missing values:")
print(clean_df)

# Fill missing values with the column average
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].mean())

print("\nDataset after filling missing values:")
print(df)

# Identify duplicate records
print("\nDuplicate records:")
print(df.duplicated())

# Remove duplicate records
df = df.drop_duplicates()
print("\nDataset after removing duplicates:")
print(df)
