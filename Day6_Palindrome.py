# Task 1 — Check if a string is a palindrome (basic version)

def is_palindrome_basic(s):

    newstr = s[::-1]
    if s == newstr:
        return True
    return False

str1 = "hello"
str2 = "madam"
print("is_palindrome1 :",is_palindrome_basic(str1))
print("is_palindrome2 :",is_palindrome_basic(str2))

# Task 2 — Check if a string is a palindrome (case-insensitive + ignore spaces)

def is_palindrome_clean(s):

    s = s.lower().replace(" ","")
    new_str = s[::-1]
    if s == new_str:
        return True
    return False
    
str3 = "A man a plan a canal Panama"
print("is_palindrome3 :",is_palindrome_clean(str3))

# Task 3 — Check palindrome using two-pointer technique

def is_palindrome_two_pointer(s):

    left = 0
    right = len(s)-1

    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
        
    return True
            

str4 = "a"
print("is_palindrome4 :",is_palindrome_two_pointer(str4))

# Task 4 — Check if a number is palindrome (string method)

def is_number_palindrome_str(n):

    s1 = str(n)
    s2 = s1[::-1]
    if s1 == s2:
        return True
    return False

number = 121
print("is_palindrome5 :",is_number_palindrome_str(number))

# Task 5 — Check if a number is palindrome (without converting to string)

def is_number_palindrome_math(n):

    temp = n
    reverse_num = 0

    while temp != 0:

        reminder = temp % 10
        reverse_num = (reverse_num*10)+reminder
        temp //=10
    if reverse_num == n:
        return True
    return False

number = 1223
print("is_number_palindrome :",is_number_palindrome_math(number))
