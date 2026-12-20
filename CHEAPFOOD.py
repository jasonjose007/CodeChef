# Best Coupon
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
    results = []
    
    for i in range(1, T + 1):
        X = int(data[i])
        discount_percent = X * 10 // 100
        discount_flat = 100
        max_discount = max(discount_percent, discount_flat)
        results.append(str(max_discount))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()