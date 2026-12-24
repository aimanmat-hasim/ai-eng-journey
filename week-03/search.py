def linear_search(bibs, target):
    for i, bib in enumerate(bibs):
        if bib==target:
            return (i)
    return -1

bibs = [105,101,110,103,108,102]
print(linear_search(bibs,103))
print(linear_search(bibs,999))

def linear_search_steps(bibs,target):
    steps = 0 
    for i, bib in enumerate(bibs):
        steps = steps + 1 
        if bib == target: 
            return i, steps
    return -1, steps 

bibs = list(range(1,10001))
print(linear_search_steps(bibs, 7342))
print(linear_search_steps(bibs,10000))

def binary_search_steps(bibs,target):
    low = 0 
    high = len(bibs) - 1
    steps = 0 

    while low<=high:
        steps = steps + 1
        mid = (low + high) // 2

        if bibs[mid] == target: 
            return mid, steps 
        elif bibs[mid] < target:
            low = mid +1
        else:
            high = mid - 1

    return -1, steps

bibs = list(range(1,10001))
print(binary_search_steps(bibs, 7342))
print(binary_search_steps(bibs,10000))
