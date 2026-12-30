# Selling Sandwiches
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

import sys

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    A = int(input_data[0])
    B = int(input_data[1])
    C = int(input_data[2])
    
    profit = A - (B + C)
    print(profit)

if __name__ == '__main__':
    main()