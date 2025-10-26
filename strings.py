# String Data Structure (Immutable)

s = 'hello'

# Append to end of string - O(n)
b = s + 'z'
print(b)

# Check if character is in string - O(n)
if 'e' in s:
    print(True)

# Access positions - O(1)
print(s[0])
