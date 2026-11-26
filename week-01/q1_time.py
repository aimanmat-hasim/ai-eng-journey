# def , defining , where storage of the function , in inserting the input

# def name_function(input):
#     # work within here (indent 4 space, what ?)
#     return output

# Contoh 
def double(n): 
    return n * 2 #multiplication 
print(double(5)) 

def to_seconds(time_str):
    h, m, s = time_str.split(":")
    c = int(h)
    d = int(m)
    e = int(s)
    return ((c*(60**2))+(d*60)+e) #straightaway calc                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 
print(to_seconds("01:23:45"))
# ^ bukan tanda kuasa for python , guna ** instead 


def to_hms(seconds):
    ho = seconds // 60**2
    bal = seconds%60**2
    m1 = bal //60
    s1 = bal%60
    return (f"{ho:02d}:{m1:02d}:{s1:02d}")
print(to_hms(5025))
