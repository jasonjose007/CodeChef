# Chef and Happy String 
# Platform: CodeChef
# Difficulty: Easy
# Topics: Data Structures

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T = int(input_data[0])
    results = []
    vowels = set("aeiou")
    
    for i in range(1, T + 1):
        s = input_data[i]
        happy = False
        count = 0
        for char in s:
            if char in vowels:
                count += 1
                if count > 2:
                    happy = True
                    break
            else:
                count = 0
        
        if happy:
            results.append("Happy")
        else:
            results.append("Sad")
            
    print("\n".join(results))

if __name__ == '__main__':
    solve()