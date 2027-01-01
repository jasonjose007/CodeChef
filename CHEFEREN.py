# Chef Eren
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    T = int(data[0])
    idx = 1
    
    out = []
    for _ in range(T):
        N = int(data[idx])
        A = int(data[idx+1])
        B = int(data[idx+2])
        idx += 3
        
        even_count = N // 2
        odd_count = N - even_count
        
        total_duration = even_count * A + odd_count * B
        out.append(str(total_duration))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()