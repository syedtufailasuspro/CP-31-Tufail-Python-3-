from collections import deque

def firstNonRepeating(stream):
    char_count = {} # Frequency map
    q = deque()     # Candidates for first non-repeating
    result = []

    for char in stream:
        # 1. Update frequency
        char_count[char] = char_count.get(char, 0) + 1
        
        # 2. Add current char to queue as a potential candidate
        q.append(char)
        
        # 3. "Clean" the queue from the front
        # If the front character has appeared more than once, it's useless.
        while q and char_count[q[0]] > 1:
            q.popleft()
            
        # 4. The front of the queue is now the first non-repeating
        if q:
            result.append(q[0])
        else:
            result.append("-1")
            
    return " ".join(result)

# Example:
# Input:  a a b c
# Output: a -1 b b
print(firstNonRepeating("aabc"))