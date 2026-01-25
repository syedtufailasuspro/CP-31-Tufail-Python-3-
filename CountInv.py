import sys
import os

if os.path.exists("input.txt") and os.path.exists("output.txt"):
    sys.stdin = open("input.txt", "r")
    sys.stdout = open("output.txt", "w")


# 1. The Merge Helper
def merge(left, right):
    i = 0
    j = 0
    count = 0
    merged = []

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            # right[j] is smaller than left[i], so it's also smaller 
            # than everything remaining in 'left'
            merged.append(right[j])
            j += 1
            count += (len(left) - i)

    merged.extend(left[i:])
    merged.extend(right[j:])
    
    return merged, count

# 2. The Recursive Sort
def merge_sort(arr):
    n = len(arr)
    if n <= 1:
        return arr, 0
    
    mid = n // 2
    
    left_sorted, left_count = merge_sort(arr[:mid])
    right_sorted, right_count = merge_sort(arr[mid:])
    
    merged_arr, split_count = merge(left_sorted, right_sorted)
    
    return merged_arr, (left_count + right_count + split_count)

# 3. Main Logic
def solve():
    # Standard input reading
    try:
        line = sys.stdin.readline()
        if not line: return
        T = int(line.strip())
        
        for _ in range(T):
            # Reading array
            arr = list(map(int, sys.stdin.readline().split()))
            # Reading K
            k = int(sys.stdin.readline())
            
            n = len(arr)
            sorted_arr = sorted(arr)
            possible = True
            total_swaps = 0
            
            for start_node in range(k):
                # Get the group using slicing
                curr_group = arr[start_node::k]
                target_group = sorted_arr[start_node::k]
                
                # Check if the group has the correct numbers
                if sorted(curr_group) != target_group:
                    possible = False
                    break
                
                # Count inversions for this group
                _, inv_count = merge_sort(curr_group)
                total_swaps += inv_count
            
            if possible:
                print(total_swaps)
            else:
                print(-1)
    except ValueError:
        pass

if __name__ == "__main__":
    solve()