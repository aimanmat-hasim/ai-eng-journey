runners = [
    {"name":"Ali", "category":"Men Open", "result":3100},
    {"name":"Zai", "category":"Women Vet", "result":3500},
    {"name":"Man", "category":"Men Open", "result":2950},
    {"name":"Raz", "category":"Men Vet", "result":3300},
    {"name":"Ila", "category":"Women Open", "result":3800},
]

# nak kena ingat 2 thing , name and masa 

def fastest_per_category(runners):
    best_time = {}
    best_name = {}

    for r in runners: 
        cat = r["category"]
        time = r["result"]
        name= r["name"]

        if cat not in best_time: 
            best_name[cat] = name
            best_time[cat] = time
        elif time< best_time[cat]:
            best_time[cat] = time
            best_name[cat] = name
    return best_name

print(fastest_per_category(runners))