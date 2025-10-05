
# 1
def max_of_three(a, b, c):
    return max(a, b, c)

# Example:
print(max_of_three(5, 9, 2))  # Output: 9 

#2
def sum_list(numbers):
    return sum(numbers)

# Example:
print(sum_list([8, 2, 3, 0, 7]))  # Output: 20


#3
def multiply_list(numbers):
    result = 1
    for num in numbers:
        result *= num
    return result

# Example:
print(multiply_list([8, 2, 3, -1, 7]))  # Output: -336


#4
def even_numbers(numbers):
    return [num for num in numbers if num % 2 == 0]

# Example:
print(even_numbers([1, 2, 3, 4, 5, 6, 7, 8, 9]))  # Output: [2, 4, 6, 8]

#5
def find_min(numbers):
    return min(numbers)

# Example:
print(find_min([4, -5, 9, 23, 0]))  # Output: -5

#6
def count_vowels(s):
    vowels = 'aeiouAEIOU'
    return sum(1 for char in s if char in vowels)

# Example:
print(count_vowels("Hello World"))  # Output: 3



