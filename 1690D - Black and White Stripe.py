import sys
import os

if os.path.exists("input.txt") and os.path.exists("output.txt"):
    sys.stdin = open("input.txt", "r")
    sys.stdout = open("output.txt", "w")

T = int(input())
for _ in range(T):
    n, k = map(int,input().split())
    s = input()

    #initialize the window with the count of B and W cells. Window length of size = k
    countW = 0
    for i in range(k):
        if s[i] == 'W':
            countW += 1
    
    res = countW
    left = 0
    for right in range(k,n):
        if s[left] == "W":
            countW -= 1
        left += 1

        if s[right] == "W":
            countW += 1
        res = min(res, countW)
    
    print(res)

