# Ticket Fine
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

import sys

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T = int(input_data[0])
    idx = 1
    
    out = []
    for _ in range(T):
        X = int(input_data[idx])
        P = int(input_data[idx+1])
        Q = int(input_data[idx+2])
        idx += 3
        
        fine = (P - Q) * X
        out.append(str(fine))
        
    print('\n'.join(out))

if __name__ == '__main__':
    main()