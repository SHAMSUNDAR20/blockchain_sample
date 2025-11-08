import mysql.connector
mydb = mysql.connector.connect(host="localhost", user="root",  password="1212",  database="Forensic",auth_plugin = 'mysql_native_password')
print(mydb)
