import sqlite3
try:
    db=sqlite3.connect('Employee')
    mycursor=db.cursor()
    data=[(3110,'Amit','IT',70000),(3290,'Adithya','Tech',70000),
          (5910,'Advika','HR',60000)]
    #mycursor.execute('''Insert INTO emp values (16666,'Ricky','IT',99999)''')
    mycursor.executemany('''insert into emp values(?,?,?,?)''',data)
    db.commit()
    print('Data inserted successfully in emp')
finally:
   db.close()