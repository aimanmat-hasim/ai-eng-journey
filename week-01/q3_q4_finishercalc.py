results = [
    {"name":"Ali", "category":"Men Open", "status":"Finished"},
    {"name":"Siti", "category":"Women Open", "status":"DNF"},
    {"name":"Sal", "category":"Women Open", "status":"Finished"},
    {"name":"Bon", "category":"Men Vet", "status":"DNF"},
    {"name":"Kai", "category":"Men Vet", "status":"Finished"},
]

def finished_participant(results):
    counts = {}
    for r in results:
        cat = r["category"]
        stat = r["status"]

        if stat != "Finished":
            continue

        if cat in counts:
            counts[cat] = counts[cat]+1
        else:
            counts[cat]= 1
    return counts
print(finished_participant(results))