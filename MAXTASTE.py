# Maximise the Tastiness
# Platform: CodeChef
# Difficulty: Easy
# Topics: Algorithms

import sys

def main():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    T = int(data[0])
    idx = 1
    
    out = []
    for _ in range(T):
        a = int(data[idx])
        b = int(data[idx+1])
        c = int(data[idx+2])
        d = int(data[idx+3])
        idx += 4
        
        max_first = max(a, b)
        max_second = max(c, d)
        out.append(str(max_first + max_second))
        
    print('\n'.join(out))

if __name__ == '__main__':
    main()