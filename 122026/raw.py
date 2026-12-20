
def sqoflistnum(a):
    l1=[]
    for each in a:
        if type(each) == int:
            l1.append(each**2)
    return l1

print(sqoflistnum([2,3,4,5,'ABCV','JHGKTU']))


