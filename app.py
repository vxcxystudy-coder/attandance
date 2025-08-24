import csv 
import mysql.connector
import terms 
#--Auth--#
admin="admin"
 # connection for sql 

try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",         
        password="123456",
        database="schlprj"
    )
    print("✅ Connection successful!")
except mysql.connector.Error as err:
    print(f"❌ Error: {err}")
cur=db.cursor()

#login page 
print("== Students Attadance Systems ==")
print("")
def login():
    username=input("enter the username : ")
    password=input("enter the password : ")
    if username ==admin and password == admin:
        print("== Welcome to the home page ==")
        return True
    else :
        print("Unknown trying to login !!!!!")
# add students 
def addstu():
    try:
         n=int(input("enter the no of students to be added : "))
         for i in range(n):
              student_id= int(input("Enter the student id : "))
              student_name= input("Enter the student name : ")
              student_class= input("Enter the student class : ")
              cur.execute("insert into students values(%s,'%s','%s')"%(student_id,student_name,student_class))
              db.commit()
              print("Student" , student_name , "Added Successfully ✅ ")
    except mysql.connector.IntegrityError as e :
        if e.errno == 1062 :
            print("❌ Error Student id already exists")

loginvalue = login()

# ===== Main Program ===== # 

if loginvalue == True :
    print("")
    print("1. DISPLAY ALL THE STUDENTS")
    print("2. ADD STUDENTS")
    print("Press . to exit ")

    option_byuser= int(input("WHICH OPERATION DO YOU WANT TO CARRY : "))

    if option_byuser == 2:
        addstu()
    elif option_byuser == 1 :
        display()
    else :
        print("exit")
        print( None )







