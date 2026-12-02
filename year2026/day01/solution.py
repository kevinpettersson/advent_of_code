
def part1(data):

    freq_map = {}

    for id in data:
        freq_map[id] = freq_map.get(id, 0) + 1

    # Sort by frequency
    desc = sorted(freq_map.items(), key=lambda x: x[1], reverse=True)

    result = 1
    for i in range(3):
        id = int(desc[i][0])
        result *= id

    return result

def part2(data):
    freq_map = {}

    for id in data:
        freq_map[id] = freq_map.get(id, 0) + 1

    # Sort by frequency
    desc = sorted(freq_map.items(), key=lambda x: x[1])

    result = 1
    for i in range(3):
        id = int(desc[i][0])
        result *= id

    return result



