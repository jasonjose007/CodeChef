# Finding Shoes
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts, Mathematics, Basic Math

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    T = int(data[0])
    idx = 1
    
    results = []
    for _ in range(T):
        N = int(data[idx])
        M = int(data[idx+1])
        idx += 2
        
        # Chef needs N right shoes and N left shoes in total.
        # He already has M left shoes.
        # So he needs to buy N right shoes.
        # For the left shoes, he needs max(0, N - M) extra left shoes.
        # Total shoes to buy = N (right shoes) + max(0, N - M) (left shoes).
        
        left_to_buy = max(0, N - M)
        right_to_buy = N
        
        results.append(str(left_to_buy + right_to_buy))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()