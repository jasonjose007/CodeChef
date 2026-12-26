# Smallest Numbers of Notes
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics, Algorithms

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    t = int(data[0])
    notes = [100, 50, 10, 5, 2, 1]
    
    results = []
    for i in range(1, t + 1):
        n = int(data[i])
        count = 0
        for note in notes:
            if n == 0:
                break
            count += n // note
            n %= note
        results.append(str(count))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()