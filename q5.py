# Q5 – Dictionary Operations 
# Create a dictionary to store student details.

# Example:

# {
#     "Name": "Rahul",
#     "Age": 20,
#     "Course": "Python",
#     "Marks": 95
# }
# Perform the following:

# 1.Display all keys.
student_details = {
    "Name": "Rahul",
    "Age": 20,
    "Course": "Python",
    "Marks": 95
}
print("All keys in the dictionary are:", list(student_details.keys()))


# 2. Display all values.

print("All values in the dictionary are:", list(student_details.values()))


# 3. Update the marks.

new_marks = int(input("Enter new marks: "))
student_details["Marks"] = new_marks


# 4. Add a new key called "City".

city = input("Enter the city: ")
student_details["City"] = city

# 5. Delete the "Age" key.

del student_details["Age"]
print("Updated student details:", student_details)