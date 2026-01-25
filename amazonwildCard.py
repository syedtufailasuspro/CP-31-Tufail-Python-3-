import sys
import os

if os.path.exists("input.txt") and os.path.exists("output.txt"):
    sys.stdin = open("input.txt", "r")
    sys.stdout = open("output.txt", "w")

T = int(input())
for _ in range(T):
    arr = list(map(int, input().split()))
    k = int(input())
    n = len(arr)

    groups = dict()

    for i in range(n):
        groups[i%k] = groups.get(i%k, []) + [arr[i]] 

    sorted_arr = sorted(arr)

    for group in groups:
        start = group
        res = True
        for num in sorted(groups[group]):
            if num != sorted_arr[start]:
                res = False
                break
            start += k
        if not res:
            break
    
    if not res:
        print(-1)
    else:
        #find min moves
