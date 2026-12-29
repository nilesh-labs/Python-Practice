import sqlite3
try:
    db=sqlite3.connect('employee')
    mycursor=db.cursor()
    mycursor.execute('delete from emp where empID=3290')
except Exception as E:
    print('Unable to interact with db',E)
else:
    db.commit()
    print('Data deleted successfully from emp')
