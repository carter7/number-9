# performance_lab.py
# Author: Christian Carter
# Purpose: Solve 5 coding problems and analyze time and space performance.

# --------------------------------------------------------
# PROBLEM 1: Find the largest number in a list
# --------------------------------------------------------

def find_largest(nums):
    """Return the largest number in a list."""
    if not nums:
        return None  # handle empty list
    largest = nums[0]
    for n in nums:
        if n > largest:
            largest = n
    return largest

# Test Cases
print(find_largest([3, 8, 1, 6]))  # 8
print(find_largest([-5, -2, -10]))  # -2
print(find_largest([]))  # None

'''
Analysis:
- Best, worst, and average case time: O(n) — must check every item once.
- Space complexity: O(1) — uses one variable to store largest number.
- Optimization: Already simple and efficient.
- Trade-off: None, this is a direct approach.
'''

# --------------------------------------------------------
# PROBLEM 2: Check if a word is a palindrome
# --------------------------------------------------------

def is_palindrome(word):
    """Return True if a word reads the same backward."""
    word = word.lower()
    return word == word[::-1]

# Test Cases
print(is_palindrome("madam"))  # True
print(is_palindrome("hello"))  # False
print(is_palindrome("Racecar"))  # True

'''
Analysis:
- Time complexity: O(n) — needs to reverse and compare the string.
- Space complexity: O(n) — because of the reversed string copy.
- Could be optimized using two pointers without extra memory.
- Trade-off: The current version is easier to read.
'''

# --------------------------------------------------------
# PROBLEM 3: Count how many times an element appears
# --------------------------------------------------------

def count_occurrences(nums, target):
    """Count how many times a number appears in a list."""
    count = 0
    for n in nums:
        if n == target:
            count += 1
    return count

# Test Cases
print(count_occurrences([1, 2, 2, 3, 2], 2))  # 3
print(count_occurrences([], 5))  # 0

'''
Analysis:
- Time complexity: O(n) — checks every item in list.
- Space complexity: O(1) — uses one counter variable.
- Optimization: Could use Python’s built-in count() for speed.
- Trade-off: Manual counting shows logic more clearly.
'''

# --------------------------------------------------------
# PROBLEM 4: Get sum of all even numbers
# --------------------------------------------------------

def sum_of_evens(nums):
    """Return the sum of all even numbers in a list."""
    total = 0
    for n in nums:
        if n % 2 == 0:
            total += n
    return total

# Test Cases
print(sum_of_evens([1, 2, 3, 4, 5, 6]))  # 12
print(sum_of_evens([7, 9, 11]))  # 0

'''
Analysis:
- Time complexity: O(n) — must check every number once.
- Space complexity: O(1) — uses one total variable.
- Already optimized; list comprehension would use more memory.
- Trade-off: Simple loop is clear and efficient.
'''

# --------------------------------------------------------
# PROBLEM 5: Sort a list of numbers
# --------------------------------------------------------

def sort_numbers(nums):
    """Return a sorted version of the list."""
    return sorted(nums)

# Test Cases
print(sort_numbers([5, 1, 4, 2]))  # [1, 2, 4, 5]
print(sort_numbers([]))  # []

'''
Analysis:
- Time complexity: O(n log n) — uses Python’s built-in Timsort algorithm.
- Space complexity: O(n) — because it creates a new sorted list.
- Optimization: Sorting in place could save space.
- Trade-off: Built-in sorted() is fast and easy to use.
'''

# --------------------------------------------------------
# OPTIMIZATION EXAMPLE (Refactor)
# --------------------------------------------------------

# Let’s optimize Problem 2 (palindrome) to use less memory.

def is_palindrome_optimized(word):
    """Check if a word is a palindrome using two pointers."""
    word = word.lower()
    left, right = 0, len(word) - 1
    while left < right:
        if word[left] != word[right]:
            return False
        left += 1
        right -= 1
    return True

# Test Cases
print(is_palindrome_optimized("madam"))  # True
print(is_palindrome_optimized("hello"))  # False

'''
Optimization Comparison:
- Old version: O(n) time, O(n) space (because of reversed copy)
- New version: O(n) time, O(1) space (no extra string used)
- Trade-off: The new one is a bit longer but more memory-efficient.
'''
