# Food Costs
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
    
    # A week has 7 days.
    # Mess food on 6 days (Monday to Saturday) -> 6 * X
    # Restaurant food on 1 Sunday -> 1 * Y
    total_cost = 6 * X + Y
    print(total_cost)

if __name__ == '__main__':
    main()