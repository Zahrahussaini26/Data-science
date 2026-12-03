def student_result(name, *marks):

    # Check whether marks are provided
    if len(marks) == 0:
        return {
            "Name": name,
            "Message": "No marks provided"
        }

    # Calculate total and average
    total = sum(marks)
    average = total / len(marks)

    # Determine pass or fail
    if average >= 50:
        status = "Pass"
    else:
        status = "Fail"

    # Return results as a dictionary
    return {
        "Name": name,
        "Total": total,
        "Average": average,
        "Status": status
    }


# Test the function
student1 = student_result("Amina", 70, 80, 75)
student2 = student_result("Maya", 45, 38, 51, 42)
student3 = student_result("Nora")

print(student1)
print(student2)
print(student3)