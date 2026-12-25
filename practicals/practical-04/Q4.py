# Q4. Perform species-wise analysis using Pandas. (5 M)
# a. Group the dataset based on the species column.
# b. Calculate the average sepal length, sepal width, petal length and petal width for each species.
# c. Identify the species having the highest average petal length.

# Group dataset based on species
species_group = df.groupby("species")

# Calculate average of all numerical columns
average_values = species_group[[
    "sepal_length",
    "sepal_width",
    "petal_length",
    "petal_width",
]].mean()

# Display average values
print("Species-wise Average:")
print(average_values)

# Find species with highest average petal length
highest_species = average_values["petal_length"].idxmax()
print("\nSpecies with highest average petal length:")
print(highest_species)