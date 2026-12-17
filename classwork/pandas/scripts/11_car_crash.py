import seaborn as sns
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = sns.load_dataset('car_crashes')

print(df)


# 1. Create NumPy array of total crashes
crashes = np.array(df['total'])
print("Total Crashes: ")
print(crashes)

# 2. Create Series for alcohol-related crashes
alcohol = pd.Series(df['alcohol'])
print("Alcohol-related Crashes:")
print(alcohol)


# 3. Check missing values and fill not_distracted with mean
print("Missing Values:")
print(df.isnull().sum())


df['not_distracted'] = df['not_distracted'].fillna(
    df['not_distracted'].mean()
)

print("After Filling Missing Values:")
print(df['not_distracted'])

# 4. Select rows where speeding is greater than median
median_speeding = df['speeding'].median()

result = df[df['speeding'] > median_speeding]

print("Rows where Speeding is Greater than Median:")
print(result)

# 5. Scatter plot of alcohol vs speeding
plt.scatter(df['alcohol'], df['speeding'])

plt.xlabel('Alcohol')
plt.ylabel('Speeding')
plt.title('Alcohol vs Speeding')


plt.show()