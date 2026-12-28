def inc(x):
    return x+1

def dec(x):
    return x-1

def operate(fun,num):
    res=fun(num)
    return res


if __name__=='__main__':
    print(operate(inc,5))
    print(operate(dec,7))