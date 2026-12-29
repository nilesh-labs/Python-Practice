import sqlite3
try:
    db=sqlite3.connect('employee')
    mycursor=db.cursor()
    mycursor.execute('''Create table if not exists emp
    (empID int NOT NULL, empName text, dept text, sal int,
    PRIMARY KEY(empID))''')
except Exception as E:
    print('Unable to interact with the DB', E)

else:
    print('Table Created successfully.')

finally:
    db.close()