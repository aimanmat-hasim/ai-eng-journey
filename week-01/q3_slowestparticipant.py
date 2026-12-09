  
runners = [
    {"name":"Ali", "category":"Men Open", "result":3100},
    {"name":"Zai", "category":"Women Vet", "result":3500},
    {"name":"Man", "category":"Men Open", "result":2950},
    {"name":"Raz", "category":"Men Vet", "result":3300},
    {"name":"Ila", "category":"Women Open", "result":3800},
]

# nak kena ingat 2 thing , name and masa 

def slowest_per_category(runners):
    slowest_time = {}
    slowest_name = {}

    for r in runners: 
        cat = r["category"]
        time = r["result"]
        name= r["name"]

        if cat not in slowest_time: 
            slowest_name[cat] = name
            slowest_time[cat] = time
        elif time > slowest_time[cat]:
            slowest_time[cat] = time
            slowest_name[cat] = name
    return slowest_name

print(slowest_per_category(runners))