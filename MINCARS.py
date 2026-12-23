# Minimum Cars required
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics, Basic Math

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    t = int(data[0])
    results = []
    
    for i in range(1, t + 1):
        n = int(data[i])
        # Minimum cars for N people, with each car holding at most 4 people.
        # This is equivalent to ceil(N / 4).
        cars = (n + 3) // 4
        results.append(str(cars))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()