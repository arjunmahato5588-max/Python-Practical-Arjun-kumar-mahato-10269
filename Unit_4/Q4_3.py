# Name: Arjun Kumar Mahato
# Roll No: RU-25-10269
# Unit: 4
# Question: 4.3

import numpy as np

np.random.seed(10)
data = np.random.randint(10, 101, 120)
matrix = data.reshape(30, 4)
weekly = matrix.reshape(3, 10, 4)

print("30-day data (30 x 4):")
print(matrix)
print("\nWeekly view (3 x 10 x 4):")
print(weekly)

print("\nRow-wise sum:")
print(np.sum(matrix, axis=1))
print("Column-wise mean:")
print(np.mean(matrix, axis=0))
print("Column-wise standard deviation:")
print(np.std(matrix, axis=0))
print("Highest average store index:", np.argmax(np.mean(matrix, axis=0)))

print("\nFirst week:")
print(weekly[0])
print("Store 1 values:")
print(matrix[:, 0])

limit = np.percentile(matrix, 90)
outliers = matrix[matrix > limit]
print("\n90th percentile:", limit)
print("Values above 90th percentile:", outliers)

minimum = np.min(matrix, axis=0)
maximum = np.max(matrix, axis=0)
normalized = (matrix - minimum) / (maximum - minimum)
print("\nNormalized matrix:")
print(np.round(normalized, 2))

cleaned = matrix.astype(float)
for col in range(cleaned.shape[1]):
    column = cleaned[:, col]
    median = np.median(column[column >= 15])
    column[column < 15] = median

print("\nMatrix after replacing low values:")
print(cleaned)
