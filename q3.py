# Q3 – Tuple Operations
# Create a tuple of 10 numbers.

numbers = (5, 15, 15, 25, 25, 30, 35, 45, 45, 50)

# Write a program to:

# 1.Display the tuple.


print("The tuple is:", numbers)

# 2.Count how many times a particular number occurs.


particular_number = int(input("Enter a number to count its occurrences: "))
count = numbers.count(particular_number)
print(f"The number {particular_number} occurs {count} times in the tuple.")


# 3.Find the maximum value.


max_value = max(numbers)
print("The maximum value in the tuple is:", max_value)


# 4.Find the minimum value.


min_value = min(numbers)
print("The minimum value in the tuple is:", min_value)


# 5.Display the tuple in reverse order.


reversed_tuple = numbers[::-1]
print("The tuple in reverse order is:", reversed_tuple)