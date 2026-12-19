# Time Penalty
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

import sys

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    X = int(input_data[0])
    Y = int(input_data[1])
    
    total_penalty = X + 10 * Y
    print(total_penalty)

if __name__ == '__main__':
    main()