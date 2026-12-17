
import numpy as np

# ==========================================
# 1. Create 0-D, 1-D, 2-D and 3-D Arrays
# ==========================================

print("\n1. ARRAY DIMENSIONS")

arr0 = np.array(10)
arr1 = np.array([10, 20, 30, 40])
arr2 = np.array([[10, 20], [30, 40]])
arr3 = np.array([[[1, 2], [3, 4]],
                 [[5, 6], [7, 8]]])

for arr in [arr0, arr1, arr2, arr3]:
    print("Array:\n", arr)
    print("Dimensions:", arr.ndim)
    print("Shape:", arr.shape)
    print("Size:", arr.size)
    print()


# ==========================================
# 2. Using np.arange()
# ==========================================

print("\n2. ARANGE")

arr = np.arange(1, 101, 5)
print(arr)


# ==========================================
# 3. Using np.linspace()
# ==========================================

print("\n3. LINSPACE")

arr = np.linspace(1, 50, 10)
print(arr)


# ==========================================
# 4. Initialized Arrays
# ==========================================

print("\n4. INITIALIZED ARRAYS")

zeros = np.zeros((3, 3))
ones = np.ones((4, 4))
full = np.full((2, 3), 100)

print("Zero Matrix:\n", zeros)
print("Ones Matrix:\n", ones)
print("Full Matrix:\n", full)


# ==========================================
# 5. Random Integers and Statistics
# ==========================================

print("\n5. RANDOM NUMBERS")

arr = np.random.randint(1, 101, 20)

print("Random Array:", arr)
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Average:", np.mean(arr))
print("Sum:", np.sum(arr))


# ==========================================
# 6. Logarithmically Spaced Values
# ==========================================

print("\n6. LOGSPACE")

arr = np.logspace(1, 5, 5)
print(arr)


# ==========================================
# 7. Data Type Conversion
# ==========================================

print("\n7. DATA TYPE CONVERSION")

arr = np.array([10.5, 20.8, 30.9, 40.2])

int_arr = arr.astype(int)
float32_arr = arr.astype(np.float32)
float64_arr = arr.astype(np.float64)

print("Integer Array:", int_arr)
print("Integer Dtype:", int_arr.dtype)

print("Float32 Array:", float32_arr)
print("Float32 Dtype:", float32_arr.dtype)

print("Float64 Array:", float64_arr)
print("Float64 Dtype:", float64_arr.dtype)


# ==========================================
# 8. Array Properties
# ==========================================

print("\n8. ARRAY PROPERTIES")

arr = np.arange(1, 26).reshape(5, 5)

print(arr)
print("Shape:", arr.shape)
print("Size:", arr.size)
print("Dimensions:", arr.ndim)
print("Data Type:", arr.dtype)
print("Item Size:", arr.itemsize)


# ==========================================
# 9. Memory Consumption
# ==========================================

print("\n9. MEMORY CONSUMPTION")

arr = np.arange(100, dtype=np.int64)

memory = arr.size * arr.itemsize

print("Size:", arr.size)
print("Item Size:", arr.itemsize)
print("Total Memory:", memory, "bytes")


# ==========================================
# 10. Positive and Negative Indexing
# ==========================================

print("\n10. INDEXING")

arr = np.arange(10, 101)

print("First Element:", arr[0])
print("Last Element:", arr[-1])
print("Third Element:", arr[2])
print("Second Last Element:", arr[-2])


# ==========================================
# 11. 2-D Array Indexing
# ==========================================

print("\n11. 2-D ARRAY INDEXING")

a = np.array([[10, 20, 30],
              [40, 50, 60],
              [70, 80, 90]])

print("10:", a[0, 0])
print("50:", a[1, 1])
print("90:", a[2, 2])
print("30:", a[0, 2])
print("70:", a[2, 0])


# ==========================================
# 12. Array Slicing
# ==========================================

print("\n12. ARRAY SLICING")

arr = np.arange(1, 21)

print("First Five:", arr[:5])
print("Last Five:", arr[-5:])
print("Every Second Element:", arr[::2])
print("Reversed Array:", arr[::-1])


# ==========================================
# 13. Sub-Matrix Slicing
# ==========================================

print("\n13. SUB-MATRIX")

arr = np.arange(1, 26).reshape(5, 5)

print("Original Matrix:\n", arr)

sub_matrix = arr[1:4, 1:4]

print("Sub Matrix:\n", sub_matrix)


# ==========================================
# 14. 3-D Array Operations
# ==========================================

print("\n14. 3-D ARRAY")

arr = np.arange(1, 25).reshape(2, 3, 4)

print("Original Array:\n", arr)

print("First Matrix:\n", arr[0])

print("Second Matrix:\n", arr[1])

print("Last Two Columns:\n", arr[:, :, -2:])


# ==========================================
# 15. Fancy Indexing
# ==========================================

print("\n15. FANCY INDEXING")

a = np.array([10, 20, 30, 40, 50, 60, 70, 80])

result = a[[1, 3, 5, 7]]

print("Selected Elements:", result)


# ==========================================
# 16. Boolean Masking
# ==========================================

print("\n16. BOOLEAN MASKING")

arr = np.random.randint(1, 101, 20)

print("Original Array:", arr)

print("Values > 50:", arr[arr > 50])

print("Values < 25:", arr[arr < 25])

print("Values between 30 and 70:",
      arr[(arr >= 30) & (arr <= 70)])


# ==========================================
# 17. Student Marks Analysis
# ==========================================

print("\n17. STUDENT MARKS ANALYSIS")

marks = np.array([45, 78, 90, 32, 88,
                  56, 95, 25, 67, 85])

print("Marks > 60:", marks[marks > 60])

print("Marks < 35:", marks[marks < 35])

print("Count of Marks >= 60:", np.sum(marks >= 60))

marks[marks < 35] = 0

print("Modified Marks:", marks)

print("Average Marks:", np.mean(marks))


# ==========================================
# 18. Iteration Using np.nditer()
# ==========================================

print("\n18. NDITER")

arr = np.array([[10, 20, 30],
                [40, 60, 70],
                [80, 90, 100]])

total = 0
even_count = 0
greater_than_50 = []

print("Individual Elements:")

for i in np.nditer(arr):

    print(i)

    total += i.item()

    if i % 2 == 0:
        even_count += 1

    if i > 50:
        greater_than_50.append(i.item())

print("Total Sum:", total)
print("Even Count:", even_count)
print("Values > 50:", greater_than_50)


# ==========================================
# 19. Iteration Using np.ndenumerate()
# ==========================================

print("\n19. NDENUMERATE")

arr = np.array([[10, 20, 30],
                [40, 60, 70],
                [80, 90, 100]])

for index, value in np.ndenumerate(arr):

    if index[0] == index[1]:
        print("Index:", index, "Value:", value)


# ==========================================
# 20. Sales Data Analysis
# ==========================================

print("\n20. SALES ANALYSIS")

sales = np.array([1000, 2500, 500, 4000,
                  1500, 5000, 3000, 800])

print("Total Sales:", np.sum(sales))

print("Maximum Sales:", np.max(sales))

print("Minimum Sales:", np.min(sales))

print("Sales > 2000:", sales[sales > 2000])

sales[sales < 1000] = 1000

print("Modified Sales:", sales)

print("Average Sales:", np.mean(sales))


# ==========================================
# 21. Employee Salary Analysis
# ==========================================

print("\n21. EMPLOYEE SALARY ANALYSIS")

salary = np.array([25000, 35000, 45000, 20000,
                   60000, 55000, 30000, 75000])

print("Highest Salary:", np.max(salary))

print("Lowest Salary:", np.min(salary))

print("Salaries > 40000:", salary[salary > 40000])

salary = salary * 1.10

print("Updated Salaries:", salary)

print("Count of Salaries > 50000:",
      np.sum(salary > 50000))

print("Average Salary:", np.mean(salary))
