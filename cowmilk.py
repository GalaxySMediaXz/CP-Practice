N = list(map(int,input().split()))
W = int(input())

max_found = 0

def search(index,current_milk: list):
    global max_found
    if sum(current_milk) > W: return
    if index == len(N):
        max_found = max(max_found,sum(current_milk))
        return
    
    current_milk.append(N[index])

    search(index+1,current_milk)
    current_milk.pop()
    
    search(index+1,current_milk)

search(0,[])

print(max_found)