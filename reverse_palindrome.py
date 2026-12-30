def reverse_string(s):
    result = ""
    for ch in s:
        result = ch + result

    return result

def is_palindrome(s):
    cleaned = s.lower().replace(" ", "")
    
    return cleaned == reverse_string(cleaned)

print(is_palindrome("Never Odd Or Even"))
