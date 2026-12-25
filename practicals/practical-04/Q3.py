# Q3. Calculate the following statistical measures for all four numerical columns using NumPy: (5 M)
# a. Mean
# b. Median
# c. Standard deviation
# Store the calculated results in a Pandas DataFrame and display the statistical summary.

# Select numerical columns
columns = [
    "sepal_length",
    "sepal_width",
    "petal_length",
    "petal_width",
]

mean_values = np.mean(df[columns], axis=0)      # Calculate mean
median_values = np.median(df[columns], axis=0)  # Calculate median
std_values = np.std(df[columns], axis=0)        # Calculate standard deviation

# Create DataFrame
statistics = pd.DataFrame({
    "Mean": mean_values,
    "Median": median_values,
    "Standard Deviation": std_values,
}, index=columns)

print("Statistical Summary:")  # Display statistical summary
print(statistics)