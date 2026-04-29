vowels = ["a", "e", "i", "o", "u"]

inp = input().lower()

counter = 0

for char in inp:
    if char in vowels:
        counter += 1

print(counter)