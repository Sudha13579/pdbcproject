
import mysql.connector
def db_connection_func():
    return mysql.connector.connect(host="localhost",user="root",password="Smysql@123",database="pdbc")
