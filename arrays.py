# Create array
arr = [1, 2, 3]
print(arr)

# Append - Insert element at the end of array - On average: O(1)
#
# Python uses dynamic arrays but under the hood they are static arrays 
# that have double the size of the filled array, so essentially you modify 
# the array element toward the end to append an element to the array. 
# 
# However, when the static array is filled up, it is copied and then 
# a new array is created with the copied elements and double the size 
# of the previously filled static array. This is why it is "On average: O(1)".

arr.append(4)
print(arr)

# Pop - Deleting element at the end of array - O(1)
#
# Essentially, modifying the last element of the array
# by removing it.
#
# No need to go through the array or copy the array so O(1).

arr.pop()
print(arr)

# Insert (not at the end of array) - O(n)
#
# 
arr.insert(1, 7)
print(arr)

# Delete O(n)
arr.remove(3)
print(arr)

# Modify an element O(1)
arr[0] = 9
print(arr)

# Accessing element given index i - O(1)
print(arr[0])

# Checking if array has an element - O(n)
if 7 in arr:
    print(True)

# Checking length - O(1) 
# Python stores the length of an array when it is created.
print(len(arr))