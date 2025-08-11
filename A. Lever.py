import sys
import os

if os.path.exists("input.txt") and os.path.exists("output.txt"):
    sys.stdin = open("input.txt", "r")
    sys.stdout = open("output.txt", "w")

T = int(input())
for _ in range(T):
    # your code here
    n = int(input())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))

    total = 1
    for i in range(n):
        total += max(0,a[i]-b[i])

    print(total)