
T = int(input())
for _ in range(T):
    n = int(input())
    arr = list(map(int, input().split()))

    prefix = []
    curr = 0

    for i in range(n):
        curr += arr[i]
        prefix.append(curr)
    
    res = 0
    for k in range(0,n//2+1):
        if n%(k+1) == 0:
            start = k
            prev = k
            maxSum = prefix[k]
            minSum = prefix[k]
            for i in range(start+k+1,n,k+1):
                curr_sum = prefix[i] - prefix[prev]
                maxSum = maxSum if maxSum > curr_sum else curr_sum
                minSum = minSum if minSum < curr_sum else curr_sum
                prev = i
            res = max(res,maxSum-minSum)
    print(res)
    



