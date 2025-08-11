import sys
import os

if os.path.exists("input.txt") and os.path.exists("output.txt"):
    sys.stdin = open("input.txt", "r")
    sys.stdout = open("output.txt", "w")

T = int(input())
for _ in range(T):
    n, r, b = map(int,input().split())
    check = False
    
    total_r_box = b + 1
    max_r_in_box =  (r // total_r_box) 
    extra = r % total_r_box
    copy = max_r_in_box

    while r>max_r_in_box:
        if check:
            b -= 1
            print('B',end="")
        else:
            while max_r_in_box>0:
                print('R',end="")
                r -= 1
                max_r_in_box -= 1
            if extra >0:
                print('R',end="")
                r -= 1
                extra -= 1

        max_r_in_box = copy

        check = not check

    print('B',end="")
    while r > 0:
        print('R',end="")
        r -= 1
        if extra >0:
            print('R',end="")
            r -= 1
            extra -= 1

    print()
