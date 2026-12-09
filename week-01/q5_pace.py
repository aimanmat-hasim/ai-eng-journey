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

print(pace(10, "00:50:00"))    # "05:00/km"
print(pace(21.1, "01:45:30"))  # "05:00/km"