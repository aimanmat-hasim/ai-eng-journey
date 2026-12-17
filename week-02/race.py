import csv 

def to_seconds(time_str):
    h, m, s = time_str.split(":") # hour min second - nak kena list for split thingy 
    c = int(h) # variable for operation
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






def build_finishers(runners): #nak build finisher 
    finishers = [] # tempat kita simpan finisher list 

    for r in runners:
        stat = r["status"].strip()
        if stat !="Finished": # kalau tak finished tak perlu nak update list 
            continue

        r["seconds"] = to_seconds(r["finish_time"]) # from second csv , kita tukar ikut format kita 
        r["pace"] = pace(10,r["finish_time"]) # similar thing like seconds 
        finishers.append(r)
    return finishers

for f in build_finishers(runners):
    print(f["name"], f["finish_time"], f["pace"])



def get_seconds(r):
    return r["seconds"]

finishers = build_finishers(runners)
ranked = sorted(finishers, key =get_seconds)

for no, r in enumerate(ranked, start=1):
    r["rank"] = no
    print(no, r["name"], r["finish_time"], r["pace"]) 


groups = {} # tempat kita accumulate it 
for r in ranked : 
    cat = r["category"]
    if cat not in groups:
        groups[cat] = []#use the define group 
        
    
    groups[cat].append(r)

for cat in groups:
    print(f"\n== {cat} ==")
    r["cat_rank"] = no
    for no, r in enumerate(groups[cat], start = 1):
        r["cat_rank"] = no 
        print(no, r["name"], r["finish_time"], r["pace"])


with open("week-02/results_ranked.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "rank", "cat_rank","bib", "name","category","finish_time","pace"
    ])
    writer.writeheader()
    for r in ranked:
        writer.writerow({
            "rank": r["rank"],
            "cat_rank":r["category"],
            "bib": r["bib"],
            "name": r["name"],
            "category": r["category"],
            "finish_time": r["finish_time"],
            "pace": r["pace"], 
        })