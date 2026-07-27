# Q1 – List Operations 


# Accept 10 integer values from the user and store them in a list.


input_list = []
for i in range(10):
    num = int(input(f"Enter integer {i + 1}: "))
    input_list.append(num)
    

# Perform the following operations:


#1. Display the list.

print("your list is : ", input_list)


#2. Find the largest number.

largest_number = max(input_list)
print("The largest number is:", largest_number)


#3. Find the smallest number.

smallest_number = min(input_list)
print("The smallest number is:", smallest_number)


#4. Calculate the sum of all elements.

sum_of_elements = sum(input_list)
print("The sum of all elements is:", sum_of_elements)


#5. Calculate the average.

average = sum_of_elements / len(input_list)
print("The average is:", average)


#6.Display only even numbers.


even_numbers = [num for num in input_list if num % 2 == 0]
print("Even numbers in the list are:", even_numbers)


#7. Display only odd numbers.


odd_numbers = [num for num in input_list if num % 2 != 0]
print("Odd numbers in the list are:", odd_numbers)

