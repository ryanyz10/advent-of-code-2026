chars = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

def run_part_one():
    dist = 0
    curr_pos = 0

    with open('input.txt', 'r') as file:
        input = file.read().strip()
        for c in input:
            next_pos = chars[c]

            if next_pos <= curr_pos:
                dist += 5 - curr_pos + 1 + next_pos
            else:
                dist += next_pos - curr_pos

            curr_pos = next_pos

    print(dist)

def run_part_two():
    char_counts = {
        'r': 0,
        'o': 0,
        'y': 0,
        'g': 0,
        'b': 0,
        'v': 0,
    }

    with open('input.txt', 'r') as file:
        input = file.read().strip()
        for c in input:
            char_counts[c] = char_counts[c] + 1

    dist = char_counts['r'] * 6
    curr_pos = 0
    ordering = ['v', 'b', 'g', 'y', 'o']

    for c in ordering:
        if char_counts[c] == 0:
            continue

        next_pos = chars[c]
        # transition to next waypoint
        if next_pos < curr_pos:
            dist += 5 - curr_pos + 1 + next_pos
        else:
            dist += next_pos - curr_pos

        dist += (char_counts[c] - 1) * 6
        curr_pos = next_pos

    print(dist)

if __name__ == "__main__":
    run_part_two()
