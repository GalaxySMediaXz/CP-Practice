cn = {"a" : "ace", "j" : "jack", "q" : "queen", "k" : "king"}
gn = {"h" : "hearts", "d" : "diamonds", "c" : "clubs", "s" : "spades"}

card = input().strip().lower()

if len(card) == 3:
    print(card[0:2],"of",gn[card[2]])
else:
    if card[0].isalpha():
        print(cn[card[0]],"of",gn[card[1]])
    else:
        print(card[0],"of",gn[card[1]])