# Q2 – String Operations
# Accept a string from the user.


input_string = input("enter a string : ")


# Perform the following operations:

# 1.Count the number of vowels.

vowels = "aeiouAEIOU"
vowel_count = sum(1 for char in input_string if char in vowels)
print("Number of vowels:", vowel_count)


# 2.Count the number of consonants.

consonants = "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ"
consonant_count = sum(1 for char in input_string if char in consonants)
print("Number of consonants:", consonant_count)


# 3.Reverse the string.

reversed_string = input_string[::-1]
print("Reversed string:", reversed_string)


# 4.Check whether the string is a palindrome.

if input_string == reversed_string:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")


# 5.Count the total number of words.

word_count = len(input_string.split())
print("Total number of words:", word_count)