s: str = "radar"
is_palindrome: bool = True

i: int = 0
j: int = len(s) - 1

while i < j:
    if s[i] != s[j]:
        is_palindrome = False

    i += 1
    j -= 1

if is_palindrome:
    print(f"{s} is a palindrome")