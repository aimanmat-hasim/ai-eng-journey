x = "10-20"
bahagian = x.split("-")
print(bahagian)
print(bahagian[0])
print(bahagian[1]) # python start kira dari 0 , bukan 1 , which 1 (2)

a, b = x.split("-")
print(a)
print(b)

print(a+b) # masih lagi string , so dia gabungkan je
print(int(a)+(int(b))) # dah jadi value number , so campur 

y = "01:23:45"
h, m, s = y.split(":")
c = int(h)
d = int(m)
e = int(s)
print((c*(60**2))+(d*60)+(e))



