from collections import defaultdict
from math import gcd

def solve():
    n, k = map(int, input().split())
    s = list(map(int, input().split()))
    t = list(map(int, input().split()))
    
    # The key insight: two values x and y are in the same equivalence class
    # if gcd(x, k) = gcd(y, k) AND x ≡ y (mod gcd(x, k))
    
    def get_class(x):
        g = gcd(x, k)
        return (g, x % g)
    
    count_s = defaultdict(int)
    count_t = defaultdict(int)
    
    for x in s:
        count_s[get_class(x)] += 1
    
    for x in t:
        count_t[get_class(x)] += 1
    
    return count_s == count_t

T = int(input())
for _ in range(T):
    if solve():
        print("YES")
    else:
        print("NO")