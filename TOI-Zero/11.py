inputText = input("")
encodedText = ""

counter = 0

for i in range(0,5):
    counter += 1
    if i == 4:
        encodedText += str(counter)+inputText[i]
        counter = 0
        break
    if inputText[i+1] != inputText[i]:
        encodedText += str(counter)+inputText[i]
        counter = 0

print(encodedText)