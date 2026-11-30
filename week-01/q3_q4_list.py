statuses = ["Finished", "DNF" , "Finished", "DNS", "Finished", "DNF"]

def count_statuse(statuses):
    counts = {}

    for s in statuses:
        if s in counts:
            counts[s] = counts[s] + 1
        else:
            counts[s] = 1
    return counts 
print(count_statuse(statuses))