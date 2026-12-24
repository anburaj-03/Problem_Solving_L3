
arr = [10, 20, 30, 40, 50, 60]
key = 50
start = 0
end = len(arr) - 1
count = 0

while start <= end:
    mid = (start + end) // 2
    count += 1

    if arr[mid] == key:
        print("yes found")
        break

    elif arr[mid] < key:
        start = mid + 1

    else:
        end = mid - 1

if start > end:
    print("not found")

print("Comparisons:", count)