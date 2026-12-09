colors = ["red","blue","red","green","red"]

def colors_count(colors):
    counts = {}

    for s in colors :
        if s in counts:
            counts[s] = counts[s] + 1
        else:
            counts[s] = 1
    return counts
print(colors_count(colors))


