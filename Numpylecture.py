import numpy as np
# numbers = np.array([10, 20, 30,40,50])
# print(numbers)
# print(numbers * 2)
# print(numbers+5)
# print(numbers - 3)
# print(numbers / 2)
# zeros=np.zeros((3, 4))
# print(zeros)
# once=np.ones(5)
# print(once)
# arr=np.arange(1,10)
# print(arr)
# arr2=np.linspace(1,10,5)
# print(arr2)
# arr3=np.eye(3)
# print(arr3)
#indexing and slicing
# marks = np.array([
#     [85, 90, 78],
#     [65, 75, 80],
#     [92, 88, 95],
#     [70, 60, 72]
# ])
# print(marks[0])
# print(marks[2])
# print(marks[:,1])
# print(marks[0:2, :])
# print(marks[:, 2])
#fancy indexing and boolean masking
# marks = np.array([72, 85, 90, 60, 77, 95])

# selected_marks = marks[[1, 3, 5]]

# print(selected_marks)
# mask=marks>80
# print(marks[mask])
# print(np.sum(mask))
#array operations
# a=np.array([10,20,30,40,50])
# b=np.array([2,4,5,8,100])
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# arr=np.array([[1, 2, 3], [4, 5, 6]])
# print(arr+5)
# print(arr*2)
# print(arr/10)
#broadcasting
# a = np.array([
#     [10, 20, 30],
#     [40, 50, 60]
# ])

# b = np.array([5])
# print(a + b)
# c= np.array([[1], [2]])
# print(a + c)
# a = np.array([
#     [10, 20, 30],
#     [40, 50, 60]
# ])

# b = np.array([2, 3, 4])

# print(a - b)
#statical functions
marks = np.array([60, 70, 80, 90, 100])

print(np.mean(marks))
print(np.median(marks))
print(np.std(marks))
print(np.min(marks))
print(np.max(marks))
print(np.sum(marks))