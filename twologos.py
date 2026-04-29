import sys
import itertools
import math

xA,yA,xB,yB,xC,yC = list(map(int,sys.stdin.readline().split()))

logoA = [xA,yA,"A"]
logoB = [xB,yB,"B"]
logoC = [xC,yC,"C"]

area = (xA*yA)+(xB*yB)+(xC*yC)
s = int(math.sqrt(area))
if s * s == area:
    
    for l1,l2,l3 in itertools.permutations([logoA,logoB,logoC]):
        for aRotate in range(2):
            for bRotate in range(2):
                for cRotate in range(2):
                    
                    w1, h1, letter1 = l1
                    if aRotate: w1,h1 = h1,w1

                    w2, h2, letter2 = l2
                    if bRotate: w2,h2 = h2,w2

                    w3, h3, letter3 = l3
                    if cRotate: w3,h3 = h3, w3

                    if w1 == s:
                        
                        # Stacked
                        if w2 == w3 == s and h1 + h2 + h3 == s:
                            
                            sys.stdout.write(str(s)+"\n")
                            for _ in range(h1):
                                sys.stdout.write(letter1 * w1 + "\n")
                            for _ in range(h2):
                                sys.stdout.write(letter2 * w2 + "\n")
                            for _ in range(h3):
                                sys.stdout.write(letter3 * w3 + "\n")
                                
                            sys.exit(0)
                        elif w2 + w3 == s and h2 + h1 == h3 + h1 == s:
                            
                            sys.stdout.write(str(s)+"\n")

                            for _ in range(h1):
                                sys.stdout.write(letter1 * w1 + "\n")
                            
                            for _ in range(h2):
                                sys.stdout.write(letter2 * w2)
                                sys.stdout.write(letter3 * w3 + "\n")

                            sys.exit(0)

    sys.stdout.write("-1")

else:
    sys.stdout.write("-1")