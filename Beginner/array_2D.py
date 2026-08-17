# A 2D array is like a table with rows and columns.
# In Python, we can make it with a list of lists.

# Create a 2D list with 2 rows and 3 columns
arr = [
    [10, 20, 30],
    [40, 50, 60]
]

# Print the whole list
print("2D list:")
print(arr)

# Access one value
# arr[row][column]
print("\nValue at row 0, column 1:")
print(arr[0][1])

# Access one row
print("\nFirst row:")
print(arr[0])

# Change a value
arr[1][2] = 600
print("\nAfter changing a value:")
print(arr)

# Loop through the 2D list
print("\nAll values:")
for row in arr:
    for value in row:
        print(value)
