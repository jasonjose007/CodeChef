# Bone Appetit
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

import sys

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    N = int(input_data[0])
    M = int(input_data[1])
    X = int(input_data[2])
    Y = int(input_data[3])
    
    total_treats = (N * X) + (M * Y)
    print(total_treats)

if __name__ == '__main__':
    main()