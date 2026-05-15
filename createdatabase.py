import mysql.connector
try:
    dbconnection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        passwd = "kokokhant778371663",
        database = "InformationDb"
)
    print(dbconnection)
    dbcursor = dbconnection.cursor(buffered=True)
    dbcursor.execute("CREATE DATABASE InformationDb")
    dbcursor.execute("SHOE DATABASES")
    dbcursor.execute("CREATE TABLE Inform1 (id int primary key AUTO_INCREMENT , name VARCHAR(30), age SMALLINT, attend TINYINT)")
    dbcursor.execute("ALTER TABLE Inform1 ADD hobby VARCHAR(30)")
    
    print("---Entry Userinformation---")
    name = input("Enter Your Name :")
    age = int(input("Enter Your Age :"))
    attend = input("Enter Your Attendence :")
    hobby = input("Enter Your Hobby :")

    datatype = ("INSERT INTO Inform1 (name , age, attend , hobby) values(%s,%s,%s,%s)")
    data = (name , age , attend , hobby)
    dbcursor.execute(datatype,data)
    dbconnection.commit()
    print("Successfully Data inserted {} row".format(dbcursor.rowcount))
    dbcursor.execute("SELECT * FROM Inform1")
    for i in dbcursor:
        print(i)
except mysql.connector.Error as err:
    print(err)

finally:
    if 'dbconnection' in locals() and dbconnection.is_connected():
        dbcursor.close()
        dbconnection.close()

