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

    freq = {}

    # count occurences of each color
    for color in data:
        freq[color] = freq.get(color, 0) + 1

    # the order needed for maximum distance
    order = ['r', 'v', 'b', 'g', 'y', 'o']
    waypoints = []
    for color in order:

        count = freq.get(color, 0)

        for _ in range(count):
            waypoints.append(color)
    
    return part1(waypoints)