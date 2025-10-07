# 1. Basic Function: Check if a string is a palindrome
def is_palindrome(text):
    text = text.lower().replace(" ", "")  # ignore spaces and case
    return text == text[::-1]


# 2. Return Statement: Convert score to letter grade
def get_grade(score):
    if 90 <= score <= 100:
        return "A"
    elif 80 <= score <= 89:
        return "B"
    elif 70 <= score <= 79:
        return "C"
    elif 60 <= score <= 69:
        return "D"
    else:
        return "F"


# 3. *args Practice: Multiply all numbers
def multiply_all(*args):
    product = 1
    for num in args:
        product *= num
    return product


# 4. **kwargs Practice: Print formatted information
def print_formatted_info(title, **kwargs):
    print(title.upper())
    for key, value in kwargs.items():
        print(f"{key}: {value}")




# Task 1 Example
print(is_palindrome("Never odd or even"))   # True
print(is_palindrome("Python"))             
# False

# Task 2 Example
print(get_grade(88))  # B
print(get_grade(54))  # F

# Task 3 Example
print(multiply_all(5, 2, 3, 4))  # 120
print(multiply_all(10, 0.5, 2))  # 10.0

# Task 4 Example
print_formatted_info("Student Info", name="Allenkalbo", age=20, course="BSCS", grade="A")
