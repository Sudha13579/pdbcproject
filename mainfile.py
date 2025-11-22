from adminpage import admin,student,traineer
from dbconnection import db_connection_func
print("dbconnected successfully")
print("choose your role here-------------------")
print("option1-admin")
print("option2-student")
print("option3-traineer")
option=int(input("choose your option here"))
if option==1:
    print("your are admin")
    admin()
if option==2:
    print("you are student")
    student()
if option==3:
    print("your are traineer")
    traineer()
