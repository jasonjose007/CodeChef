# Summer Heat
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics, Basic Math

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    T = int(data[0])
    results = []
    
    idx = 1
    for _ in range(T):
        xa = int(data[idx])
        xb = int(data[idx+1])
        Xa = int(data[idx+2])
        Xb = int(data[idx+3])
        idx += 4
        
        count_a = Xa // xa
        count_b = Xb // xb
        results.append(str(count_a + count_b))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()