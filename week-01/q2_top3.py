def top3(times): 
    s = sorted(times)
    return (s,s[0:3]) 
print(top3([3600,2900,4100,3100,2750])) # jangan letak koma would gave us tuple , 2 different thing resulted 


# index:   0      1      2      3      4
# s =   [2750, 2900, 3100, 3600, 4100]

# s[0:2] → ambil index 0, 1        ← berhenti SEBELUM 2
#        = [2750, 2900]

# s[0:3] → ambil index 0, 1, 2     ← berhenti SEBELUM 3
#        = [2750, 2900, 3100]