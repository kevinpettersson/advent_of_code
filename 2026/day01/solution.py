
def part1(data):

    freq_map = {}
    top_3 = [];

    for id in data:

        n = freq_map.get(id)
        freq_map.update(id, n+1)

    for key, val in freq_map.items:

        if(len(top_3) < 3):
             top_3.append((key, val))
             
        else:
            for id, val in top_3:


    for id, val in top_3:

        sum *= id*val


