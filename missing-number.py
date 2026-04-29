# import sys

# n = int(input())
# li = list(map(int,input().split()))

# sys.setrecursionlimit(n)

# def recursive(li,num):
#     if num in li:
#         return recursive(li,num-1)
#     elif num == 0:
#         return
#     else:
#         return num
    
# print(recursive(li, n))

n = int(input())
li = list(map(int,input().split()))

actual_sum = sum(li)
sum = n * (n+1) // 2

print(sum-actual_sum)