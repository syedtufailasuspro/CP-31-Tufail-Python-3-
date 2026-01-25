import sys
import os
import heapq

if os.path.exists("input.txt") and os.path.exists("output.txt"):
    sys.stdin = open("input.txt", "r")
    sys.stdout = open("output.txt", "w")

T = int(input())

for _ in range(T):
    heap = []
    n, m = map(int, input().split())
    infected = list(map(int, input().split())) 
    res = 0

    infected.sort()


    for i,j in zip(infected, infected[1:]):
        heapq.heappush(heap,-(j-i-1))
    heapq.heappush(heap, -(n - infected[-1] + infected[0] - 1))

    
    curr = 0
    while heap:
        val = -(heapq.heappop(heap)) - (curr)
        if val <= 0:
            break
            
        if val == 1:
            res += 1
            curr += 2
        else:
            res += val - 1
            curr += 4

    
    
    print(n - res)


