import csv 

def to_seconds(time_str):
    h, m, s = time_str.split(":")
    c = int(h)
    d = int(m)
    e = int(s)
    return ((c*(60**2))+(d*60)+e)

def pace(distance_km, time_str):
    total = to_seconds(time_str)
    per_km = total/distance_km
    per_km = int(per_km)
    m = per_km//60
    s = per_km%60 #baki 
    return f"{m:02d}:{s:02d}/km"

with open("week-02/race_result.csv") as f:
    runners = list(csv.DictReader(f))

    for r in runners:
        print(r)


def finishers_per_category(runners):
    counts = {} # start for count 
    for r in runners: # ayat ganti diri from dict 
        cat = r["category"]
        stat = r["status"].strip()

        if stat !="Finished": # alihkan dulu 
            continue

        if cat in counts:
            counts[cat] = counts[cat]+1
        else:
            counts[cat] = 1
    
    return counts



print(finishers_per_category(runners))






def build_finishers(runners):
    finishers = []

    for r in runners:
        stat = r["status"].strip()
        if stat !="Finished":
            continue

        r["seconds"] = to_seconds(r["finish_time"])
        r["pace"] = pace(10,r["finish_time"])
        finishers.append(r)
    return finishers

for f in build_finishers(runners):
    print(f["name"], f["finish_time"], f["pace"])



def get_seconds(r):
    return r["seconds"]

finishers = build_finishers(runners)
ranked = sorted(finishers, key =get_seconds)

for no, r in enumerate(ranked, start=1):
    print(no, r["name"], r["finish_time"], r["pace"]) 


groups = {}
for r in ranked :
    cat = r["category"]
    if cat not in groups:
        groups[cat] = []
        groups[cat].append(r)

for cat in groups:
    print(f"\n== {cat} ==")
    for no, r in enumerate(groups[cat], start = 1):
        print(no, r["name"], r["finish_time"], r["pace"])