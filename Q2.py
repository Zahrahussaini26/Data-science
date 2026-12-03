n = int(input("Enter a positive integer: "))

even_sum = 0
sum1 = 0
sum2 = 0
count = 0

if n > 0:

    for i in range(1, n + 1):

        if i % 2 == 0:
            even_sum += i
        else:
            count += 1

        if i % 3 == 0 and i % 5 == 0:
            sum1 += i

        sum2 += i

    average = sum2 / n

    print("Sum of even numbers:", even_sum)
    print("Number of odd numbers:", count)
    print("Sum of numbers divisible by both 3 and 5:", sum1)
    print("Average:", average)

else:
    print("Invalid input")