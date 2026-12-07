arr = [12, 45, 89, 23, 7]
n = 5
largest = arr[0]
i = 1
while i < n:
    if arr[i] > largest:
        largest = arr[i]
    i = i + 1
print("Largest = " + str(largest))