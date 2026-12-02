def part1(data):

    pattern = ['r', 'o', 'y', 'g', 'b', 'v']
    curr = 1
    distance = 0

    for color in data:

        # distance can be at most 6 between two waypoints
        for i in range(6):
            if color == pattern[curr]:
                distance += 1
                curr = (curr + 1) % len(pattern)
                break
            
            distance += 1
            curr = (curr + 1) % len(pattern)

    return distance


def part2(data):

    return None