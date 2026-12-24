try:
    num=int(input('Entet the number:'))
    print('Hi')
    l1=[1,2,3,4,5]
    index=int(input('enter the index no of list :'))
    print(l1[index])
    print('Before zero division test.')
    print(1/num)
    print('Good morning')
except Exception as E:
    print(E)