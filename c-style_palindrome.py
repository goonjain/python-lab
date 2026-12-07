s = "radar"
isPal = 1
i = 0
j = len(s) - 1
while i < j:
    if s[i] != s[j]:
        isPal = 0
    i = i + 1
    j = j - 1
if isPal == 1:
    print(s + " is a palindrome")