arr = ["banana", "apple", "mango", "cherry"]

small = arr[0]

for i in range(1, len(arr)):
    if arr[i] < small:
        small = arr[i]

print( small)