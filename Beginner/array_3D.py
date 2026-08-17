# A 3D array is like a stack of 2D arrays.
# It has 3 dimensions: rows, columns, and depth.
# In Python, we can make it using a list of lists of lists.

# Create a simple 3D list
arr = [
    [
        [1, 2],
        [3, 4]
    ],
    [
        [5, 6],
        [7, 8]
    ]
]

# Print the whole 3D list
print("3D list:")
print(arr)

# Access one value
# arr[depth][row][column]
print("\nValue at depth 0, row 1, column 0:")
print(arr[0][1][0])

# Access one 2D block
print("\nFirst block:")
print(arr[0])

# Change a value
arr[1][0][1] = 100
print("\nAfter changing a value:")
print(arr)

# Loop through the 3D list
print("\nAll values:")
for depth in arr:
    for row in depth:
        for value in row:
            print(value)
