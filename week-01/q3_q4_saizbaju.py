participants = [
    {"name":"Ali", "shirt": "M"},
    {"name":"Siti", "shirt": "M"},
    {"name":"Raj", "shirt": "L"},
    {"name":"Mei", "shirt": "XL"},
    {"name":"Abu", "shirt": "S"},
    {"name":"Rai", "shirt": "L"},
]

def number_shirtsize(participants):
    counts = {}

    for s in participants:
        size = s["shirt"]

        if size in counts:
            counts[size] = counts[size]+1
        else:
            counts[size]= 1
    return counts 
print(number_shirtsize(participants))