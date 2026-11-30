umur = {"Ali": 25, "Siti": 30}

print(umur["Ali"])
umur["Abu"] = 40
umur["Ali"] = 26
print("Siti" in umur) # check key 
print(umur["Ali"],umur["Abu"])

buah = ["epal","oren","pisang"]
for b in buah: 
    print(b)

runners = [
    {"name": "Ali", "category": "Men Open"},
    {"name": "Siti", "category": "Women Open"}
]

for r in runners:
    print(r["name"], r["category"])