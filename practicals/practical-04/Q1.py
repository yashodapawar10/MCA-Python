# Q1. Using the iris dataset:
# Convert the sepal_length column of the Iris dataset into a NumPy array.
# Display the first five elements and the shape of the resulting array (2M)

sepal_array = np.array(df["sepal_length"])  # Convert sepal_length into NumPy array
print("First five elements:")  # Display first five elements
print(sepal_array[:5])
print("Shape of array:")  # Display shape
print(sepal_array.shape)