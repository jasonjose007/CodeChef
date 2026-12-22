# Qualify the round
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics, Basic Math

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
        A = int(input_data[idx+1])
        B = int(input_data[idx+2])
        idx += 3
        
        total_score = A * 1 + B * 2
        if total_score >= X:
            out.append("Qualify")
        else:
            out.append("NotQualify")
            
    print('\n'.join(out))

if __name__ == '__main__':
    main()