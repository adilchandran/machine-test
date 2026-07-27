# Q4 – Set Operations
# Accept two sets from the user.

set1 = set()
set2 = set()

print("Enter elements for the first set :")
for _ in range(5):
    set1.add(input())

print("Enter elements for the second set :")
for _ in range(5):
    set2.add(input())

# Display:

# 1.Union

union_set = set1.union(set2)
print("Union of the two sets is:", union_set)


# 2. Intersection

intersection_set = set1.intersection(set2)
print("Intersection of the two sets is:", intersection_set)


# 3. Difference

difference_set = set1.difference(set2)
print("Difference of the two sets (set1 - set2) is:", difference_set)


# 4. Symmetric Difference

symmetric_difference_set = set1.symmetric_difference(set2)
print("Symmetric difference of the two sets is:", symmetric_difference_set)