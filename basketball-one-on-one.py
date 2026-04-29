inp = input("")

score = {"A": 0, "B": 0}

for index, letter in zip(range(len(inp)),inp) :
    if letter.isalpha():
        score[letter] += int(inp[index+1])

if score["A"] > score["B"]:
    print("A")
else:
    print("B")