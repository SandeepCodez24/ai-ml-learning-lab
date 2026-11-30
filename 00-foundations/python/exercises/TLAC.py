# swap code 
def swap(a,b):
    temp = a
    a = b
    b = temp
    return a,b
print(swap(5,4))

#min max
def min_max(a,b):
    small = 0
    large = 1
    if a > b: 
        small = b
        large = a
    if b > a:
        large = b
        small = a
    return small,large
print(min_max(100,20))