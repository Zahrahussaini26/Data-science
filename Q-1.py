grade = int(input("Enter your grade: "))

if grade >= 0 and grade <= 100:

    if grade >= 80:
        print("Grade: A")
    elif grade >= 70:
        print("Grade: B")
    elif grade >= 60:
        print("Grade: C")
    elif grade >= 50:
        print("Grade: D")
    else:
        print("Grade: F")

    if grade >= 50:
        print("Result: Pass")
    else:
        print("Result: Fail")

else:
    print("Invalid grade entered.")