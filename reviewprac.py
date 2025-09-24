def is_palindrome(word):
    rev=""
    for i in word:
        rev=i+rev
    if word==rev:
        return True
    else:
        return False
    
print(is_palindrome("madam"))
print(is_palindrome("hello"))




