# Bath in Winters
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
        X = int(data[idx])
        Y = int(data[idx+1])
        idx += 2
        
        water_per_person = 2 * Y
        max_people = X // water_per_person
        results.append(str(max_people))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()