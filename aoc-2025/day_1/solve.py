#!/usr/bin/python3

def solve_part_1():
    with open("input.txt") as f:
        NUM_CLICKS = 100
        pos = 50
        cnt = 0
        for line in f:
            dir = line[0]
            steps = int(line[1:].strip())
            if dir == 'R':
                pos = (pos + steps) % NUM_CLICKS
            elif dir == 'L':
                pos = (pos - (steps % NUM_CLICKS) + NUM_CLICKS) % NUM_CLICKS
            if pos == 0:
                cnt += 1
    return cnt

def solve_part_2():
    with open("input.txt") as f:
        NUM_CLICKS = 100
        pos = 50
        cnt = 0
        for line in f:
            dir = line[0]
            steps = int(line[1:].strip())
            if dir == 'R':
                new_pos = pos + steps
                cnt += new_pos // NUM_CLICKS
                pos = new_pos % NUM_CLICKS
            elif dir == 'L':
                cnt += steps // NUM_CLICKS
                if steps % NUM_CLICKS >= pos and pos != 0:
                    cnt += 1
                pos = (pos - (steps % NUM_CLICKS) + NUM_CLICKS) % NUM_CLICKS
    return cnt

print(f"Part 1: {solve_part_1()}")
print(f"Part 2: {solve_part_2()}")
