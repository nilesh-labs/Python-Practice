def fact(num):
    if num<=1:
        return 1
    else:
        return num*fact(num-1)

print(fact(5))


def sumlist(a):
    res=0
    for each in a:
        if type(each) == list:
            res=res+sumlist(each)
        else:
            res+=each
    return res