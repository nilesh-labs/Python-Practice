def splitEmp(a):
    res={}
    for each in a.split(','):
        temp=each.split(':')
        res[temp[0]]=temp[1]
    print(res)

splitEmp('1:Prashant,3:Saurabh,9:Sandeep,2:umashankar')
        