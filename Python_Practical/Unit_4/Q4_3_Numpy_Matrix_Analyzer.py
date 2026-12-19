
# Name: Manikesh Kumar
# Roll No: RU-25-10772
# Unit: 4
# Question: 4.3

import numpy as np

# Step 1: Generate 120 random values
np.random.seed(42)

data = np.random.randint(100, 1000, 120).astype(float)

print("Original 1D Array:")
print(data)

# Step 2: Reshape into 30 x 4 matrix
matrix = data.reshape(30, 4)

print("\n===== 30 x 4 MATRIX =====")
print(matrix)

# Step 3: Create weekly view (3 x 10 x 4)
weekly_view = matrix.reshape(3, 10, 4)

print("\n===== WEEKLY VIEW =====")
print(weekly_view)

# Step 4: Row-wise Statistics
print("\n===== ROW WISE STATISTICS =====")

print("Row Sum:")
print(np.sum(matrix, axis=1))

print("Row Mean:")
print(np.mean(matrix, axis=1))

print("Row Standard Deviation:")
print(np.std(matrix, axis=1))

print("Maximum Store Index per Day:")
print(np.argmax(matrix, axis=1))

# Step 5: Column-wise Statistics
print("\n===== COLUMN WISE STATISTICS =====")

print("Column Sum:")
print(np.sum(matrix, axis=0))

print("Column Mean:")
print(np.mean(matrix, axis=0))

print("Column Standard Deviation:")
print(np.std(matrix, axis=0))

print("Maximum Day Index per Store:")
print(np.argmax(matrix, axis=0))

# Step 6: Array Slicing
print("\n===== ARRAY SLICING =====")

print("First Week Data:")
print(weekly_view[0])

print("Second Week, First Store:")
print(weekly_view[1, :, 0])

print("Third Week, All Stores:")
print(weekly_view[2, :, :])

# Step 7: Boolean Indexing
percentile_90 = np.percentile(matrix, 90)

outliers = matrix[matrix > percentile_90]

print("\n===== OUTLIER DETECTION =====")
print("90th Percentile:", percentile_90)
print("Outlier Values:")
print(outliers)

# Step 8: Broadcasting
print("\n===== BROADCASTING =====")

column_totals = np.sum(matrix, axis=0)

percentage_share = (
    matrix / column_totals * 100
)

print("Percentage Share of Each Store:")
print(np.round(percentage_share, 2))

# Step 9: Introduce Invalid Values
matrix[0, 0] = np.nan
matrix[5, 2] = np.nan
matrix[10, 1] = np.nan

print("\n===== INVALID VALUES =====")
print(matrix)

# Step 10: Mask Invalid Values
masked_matrix = np.ma.masked_invalid(matrix)

print("\nMasked Matrix:")
print(masked_matrix)

# Step 11: Calculate Masked Median
column_medians = np.ma.median(
    masked_matrix, axis=0
)

print("\nColumn-wise Masked Medians:")
print(column_medians)

# Step 12: Replace Invalid Values with Medians
cleaned_matrix = np.where(
    np.isnan(matrix),
    column_medians.filled(0),
    matrix
)

print("\n===== CLEANED MATRIX =====")
print(cleaned_matrix)

print("\nInvalid Values Replaced Successfully!")

print("\nNumPy Matrix Analysis Completed!")
