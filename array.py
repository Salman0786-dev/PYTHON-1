import numpy as np

# Creating a NumPy array

arr1 = np.array([1, 2, 3, 4, 5])
print("Original Array:", arr1)

# Reshape the array (1 row, 5 columns)

arr2 = arr1.reshape(1, 5)
print("Reshaped Array (1x5):", arr2)

# Creating another array

arr3 = np.array([10, 20, 30, 40, 50])

# Arithmetic operations

print("Addition:", arr1 + arr3)
print("Subtraction:", arr3 - arr1)
print("Multiplication:", arr1 * arr3)
print("Division:", arr3 / arr1)

# Basic functions

print("Mean of arr3:", np.mean(arr3))
print("Maximum in arr3:", np.max(arr3))
print("Minimum in arr3:", np.min(arr3))
print("Square root of arr1:", np.sqrt(arr1)) 
