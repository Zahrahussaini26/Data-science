numbers = [12, 7, -4, 12, 18, 5, -3, 8, 18]

new_numbers = []
unique_numbers = []
sum_even = 0
count = 0

for i in numbers:

    if i < 0:
        count += 1
        continue

    new_numbers.append(i)

    if i not in unique_numbers:
        unique_numbers.append(i)

    if i % 2 == 0:
        sum_even += i

print("Non-negative numbers:", new_numbers)
print("Unique non-negative numbers:", unique_numbers)
print("Sum of even non-negative numbers:", sum_even)
print("Count of negative numbers:", count)
print("Elements at indices 1, 3, 5, 7:", numbers[1:8:2])