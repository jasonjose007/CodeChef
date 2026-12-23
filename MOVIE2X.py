# Watching Movies at 2x
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics, Basic Math

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    X = int(input_data[0])
    Y = int(input_data[1])
    
    # First Y minutes watched at 2x speed take Y / 2 minutes
    # Remaining (X - Y) minutes watched at normal speed take (X - Y) minutes
    total_time = (Y // 2) + (X - Y)
    print(total_time)

if __name__ == '__main__':
    solve()