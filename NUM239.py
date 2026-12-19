# Counting Pretty Numbers
# Platform: CodeChef
# Difficulty: Easy
# Topics: Algorithms, Simple Algos

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T = int(input_data[0])
    idx = 1
    
    out = []
    for _ in range(T):
        L = int(input_data[idx])
        R = int(input_data[idx+1])
        idx += 2
        
        count = 0
        for n in range(L, R + 1):
            last_digit = n % 10
            if last_digit == 2 or last_digit == 3 or last_digit == 9:
                count += 1
        out.append(str(count))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()