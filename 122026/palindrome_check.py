#PalindromeCheck.

num=int(input('Enter the no:'))

while str(num)!=str(num)[::-1]:
    num+=1
else:
    print(num)