import mysql.connector

universityConnection = mysql.connector.connect(
    user='root',
    password='password',
    host='localhost',
    database='University')

if universityConnection.is_connected():
    print("Connection Successful")


def create_table():
    universityCursor = universityConnection.cursor()
    tableCreate = ('CREATE TABLE Students ('
                   'Id INT PRIMARY KEY NOT NULL,'
                   'NAME VARCHAR(50),'
                   'EMAIL VARCHAR(100),'
                   'AGE INT,'
                   'YEAR VARCHAR(30) )')
    universityCursor.execute(tableCreate)


def insert_student(id, name, email, age, year):
    universityCursor = universityConnection.cursor()
    tableInsert = ('INSERT INTO Students '
                   '(Id, Name, Email, Age, Year)'
                   'VALUES (%s, %s, %s, %s, %s)')
    tableData = (id, name, email, age, year)
    universityCursor.execute(tableInsert, tableData)


def select_all_students():
    universityCursor = universityConnection.cursor()
    query = 'SELECT * FROM Students;'

    universityCursor.execute(query)

    for row in universityCursor.fetchall():
        print("ID:", row[0],"NAME:", row[1],"EMAIL:", row[2],"AGE:", row[3],"YEAR:", row[4])

create_table()
insert_student(1, 'John Doe', 'JohnD@gmail.com', 18, "freshman")
select_all_students()
universityConnection.commit()
universityConnection.close()
