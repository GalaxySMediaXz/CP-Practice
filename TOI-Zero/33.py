vowels = ("a", "e", "i", "o", "u")

N = int(input())
counter = 0

for _ in range(N):
    if input().strip().lower() in vowels:
        counter += 1

print(counter)
