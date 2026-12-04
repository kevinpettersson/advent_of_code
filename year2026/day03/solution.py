def part1(data):

    matrix = []

    cols = len(data[1])
    rows = len(data)

    count = 0

    for col in range(cols):
        for row in range(rows):

            if(data[col + row] == "#"):
                row2 = row + 1
                col2 = col + 1
                while(row2 < rows and col2 < cols):

                    if(data[col2] == "#")

            return
        
    return 1


def part2(data):

    return 1