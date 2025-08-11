import sys
import os

if os.path.exists("input.txt") and os.path.exists("output.txt"):
    sys.stdin = open("input.txt", "r")
    sys.stdout = open("output.txt", "w")

T = int(input())
for _ in range(T):
    n = int(input())

    for i in range(n):
        if i%2 == 0:
            print(-1, end = " ")
        else:
            if i != n-1:
                print(3, end = " ")
            else:
                print(2, end=" ")
    
    