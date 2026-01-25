import sys
import os

if os.path.exists("input.txt") and os.path.exists("output.txt"):
    sys.stdin = open("input.txt", "r")
    sys.stdout = open("output.txt", "w")

def minSwaps(arr, target):

    n = len(arr)

    visited = [0] * n
    map = [(i,val) for i,val in enumerate(arr)]

    map.sort(key= lambda x : x[1])
    
    res = 0
    for i in range(n):
        if visited[i] or map[i][0] == i:
            continue

        cycleSize = 0
        j = i
        while not visited[j]:
            visited[j] = 1
            cycleSize += 1
            j = map[j][0]
        
        if cycleSize > 0:
            res += cycleSize - 1
    return res




T = int(input())
for _ in range(T):
    arr = list(map(int, input().split()))
    k = int(input())
    n = len(arr)
    res = True
    totalSwaps = 0

    sorted_arr = sorted(arr)
    for group in range(k):

        i = group
        curr_group = []
        target = []

        while i < n:
            curr_group.append(arr[i])
            target.append(sorted_arr[i])

            i += k
        
        if sorted(curr_group) != target:
            res = False
            break
            
        totalSwaps += minSwaps(curr_group,target)
    
    if res:
        print(totalSwaps)
    else:
        print(-1)