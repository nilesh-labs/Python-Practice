import sqlite3
try:
    db=sqlite3.connect('Employee')
    cursor=db.cursor()
    cursor.execute("select * from emp")
    #print(cursor.fetchall())
    print('***************')
    # print(cursor.fetchone())
    # print('***************')
    # print(cursor.fetchmany(2))

    for each in cursor:
        print(each)


except Exception as E:
    print('Unable to fetch records',E)

