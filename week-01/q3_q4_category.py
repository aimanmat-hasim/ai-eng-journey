runners = [
    {"name": "Ali", "category":"Men Open", "time":3100},
    {"name": "Siti", "category":"Women Open", "time":3500},
    {"name": "Raj", "category":"Men Open", "time":2950},
    {"name": "Mei", "category":"Women Open", "time":3300},
    {"name": "Abu", "category":"Men Vet", "time":3800}
]

def count_per_category(runners):
    counts = {}

    for r in runners: 
        cat = r["category"]

        if cat in counts:
            counts[cat] = counts[cat] +1 # dah ada tambah 1
        else:
            counts[cat] = 1 # belum ada , mula dengan 1 
    return counts
print(count_per_category(runners))
#ambil the kategori dia 