# Q5. Create a bar graph to compare the average petal length of the three species of Iris flowers. (8M)
# - Calculate the average petal length for each species using Pandas.
# - Create a bar graph using Matplotlib.
# - Display different colours for each species.
# - Add a suitable title, X-axis label, Y-axis label.

# Calculate average petal length for each species
avg_petal = df.groupby("species")["petal_length"].mean()

# Create bar graph
plt.bar(
    avg_petal.index,
    avg_petal.values,
    color=["red", "green", "blue"],
)
plt.title("Average Petal Length of Iris Species")  # Add graph title
plt.xlabel("Species")                             # Add X-axis label
plt.ylabel("Average Petal Length")                # Add Y-axis label
plt.show()                                        # Display graph