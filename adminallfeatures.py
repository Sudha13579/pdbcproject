from dbconnection import db_connection_func
a=db_connection_func()
curobj=a.cursor()
def student_add():
    st_no=int(input("enter the student number here-----"))
    st_name=input("enter the student name here----")
    st_age=int(input("enter the student age here----------"))
    st_year=int(input("enter the student year"))
    st_dept=input("enter the student department here-------")
    curobj.execute("insert into studentofcollege (stu_admno,stu_name,stu_age,stu_year,stu_dept)values(%s,%s,%s,%s,%s)",(st_no,st_name,st_age,st_year,st_dept))
    a.commit()
    print("added successfully to db")
def student_get():
    print("you are using student feature here")
    print("if you want all the students data or based on the condition")
    op=input("enter the all or not")
    if op=="all" or op=="ALL":
        curobj.execute("select * from studentofcollege")
        allstudata=curobj.fetchall()
        print(allstudata)
    else:
        criteria1=int(input("enter the student id"))
        criteria2=input("enter the department name")
        query="select * from studentofcollege where stu_admno=%s and stu_dept==%s"
        curobj.execute(query,(criteria1,criteria2))
        few=curobj.fetchall()
        print(few,"few")
    print("get the data successfully")
def student_update():
    print("you are using updating student feature")
    s_id=int(input("enter stude id here to update his details ....   "))
    s_y=int(input("enter st year to be updated ..."))
    query="update studentofcollege set stu_year=%s where stu_admNo=%s"
    curobj.execute(query,(s_y,s_id))
    a.commit()
    print("student data updated successfully.........")
    print("update the data successfully")
def  student_delete():
    stid=int(input("enter the student id"))
    query="deletd from studentofcollege where stu_admno=%s"
    curobj.execute(query,(stid,))
    a.commit()
    print("delete the data successfully")
def recording_class():
    print(" you are using the uploaded task fuctionality")
    recording_id=int(input("enter the recording id of the task"))
    recording_topicname=input("enter the topic name")
    recording_drive_link=input("enter the recording drive link")
    recording_traineername=input("enter the traineer name")
    query="insert into recording(record_id,record_topicname,record_drive_link,record_traineer) values(%s,%s,%s,%s)"
    curobj.execute(query,(recording_id, recording_topicname,recording_drive_link,recording_traineername))
    a.commit()
    print("recording classes uploaded successfully")




# you need to have it




    
    