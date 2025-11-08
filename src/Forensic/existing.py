import mysql.connector
from flask_cors import CORS
from flask import *
app = Flask(__name__)
cors = CORS(app)
import requests

app.config['CORS_HEADERS'] = 'Content-Type'


def connect():
      return mysql.connector.connect(host="localhost", user="root",  password="",  database="forenics",auth_plugin = 'mysql_native_password',port="3307")
def fuzzylib():
        try:
                import ssdeep
                def compute_fuzzy_hash(data):
                        """
                        Compute the fuzzy hash of the given data.
                        """
                        hash_value = ssdeep.hash(data)
                        return hash_value

                # Example usage
                data1 = file
                data2 = file1

                hash1 = compute_fuzzy_hash(data1)
                hash2 = compute_fuzzy_hash(data2)

                print(f"Fuzzy Hash 1: {hash1}")
                print(f"Fuzzy Hash 2: {hash2}")

                # Compare the similarity of the two hashes
                similarity = ssdeep.compare(hash1, hash2)
                return similarity
        except:
              pass
@app.route('/forenics/insertusers', methods=["POST"], strict_slashes=False)
def insertusers():
    r=request.json
    mydb = connect()
    mycursor = mydb.cursor()
    tx = 'select uid from users order by uid desc limit 1'
    mycursor.execute(tx)
    e = mycursor.fetchall()
    if len(e) == 0:
            eid = 1
    else:
            eid = e[0][0]+1
    d="insert into users(uid,name,email,password,addresss,keydata,role)values ('%s','%s','%s','%s','%s','%s','%s')"%(eid,r['name'],r['email'],r['password'],r['addresss'],r['keydata'],'user')
    mycursor = mydb.cursor()
    mycursor.execute(d)
    mydb.commit()
    mydb.close()
    return 'e'
@app.route('/forenics/login', methods=["POST"], strict_slashes=False)
def login():
        r=request.json
        mydb = connect()
        mycursor = mydb.cursor()
        tx="select *   from users where uid='%s' and password='%s'"%(r["id"],r["password"])
        mycursor.execute(tx)
        e=mycursor.fetchone()
        mydb.close()
        return json.dumps(e)

@app.route('/forenics/viewdata', methods=["POST"], strict_slashes=False)
def viewdata():
        mydb = connect()
        mycursor = mydb.cursor()
        tx="select did,filename,codeid,caseid from data"
        mycursor.execute(tx)
        e=mycursor.fetchall()
        mydb.close()
        return json.dumps(e)
@app.route('/forenics/upload', methods = ['POST'])  
def success():  
    if request.method == 'POST':  
        f = request.files['file']
        caseid=request.form["caseid"]
        #key = get_random_bytes(8)
        key="sdsf"
        address=request.form["address"]
        private=request.form["private"]
        fuzzylib()
        uid=request.form["uid"]
        #ha=soliditycontract([address,private])
        ha="afdsf"
        f.save("static/upload/"+f.filename)  
        #received=encrypt_file(f.filename,"en"+f.filename, key)
        received="sdf"
        mydb = connect()
        mycursor = mydb.cursor()
        tx = 'select did from data order by did desc limit 1'
        mycursor.execute(tx)
        e = mycursor.fetchall()
        if len(e) == 0:
                eid = 1
        else:
                eid = e[0][0]+1
        
        
        # key = key.decode('latin-1')
        # print(key)
        # print(key)
        d="""insert into data(did,filename,codeid,keyvalue,caseid)values ("%s","%s","%s","%s","%s")"""%(eid,f.filename,received,key,caseid)
        mycursor = mydb.cursor()
        mycursor.execute(d)
        mydb.commit()
        mydb.close()
        return 'e'
@app.route('/forenics/deletedata', methods=["POST"], strict_slashes=False)
def deletedata():
        r=request.json
        mydb = connect()
        mycursor = mydb.cursor()
        tx="delete from data where did={0}".format(r['id'])
        mycursor.execute(tx)
        mydb.commit()
        mydb.close()
        return 'e'

@app.route('/forenics/viewusers', methods=["POST"], strict_slashes=False)
def viewusers():
        mydb = connect()
        mycursor = mydb.cursor()
        tx="select *   from users"
        mycursor.execute(tx)
        e=mycursor.fetchall()
        mydb.close()
        return json.dumps(e)

@app.route('/forenics/casewise', methods=["POST"], strict_slashes=False)
def casewise():
        mydb = connect()
        mycursor = mydb.cursor()
        tx="select distinct(caseid) from data"
        mycursor.execute(tx)
        e=mycursor.fetchall()
        mydb.close()
        return json.dumps(e)
@app.route('/forenics/casewisesingle', methods=["POST"], strict_slashes=False)
def casewisesingle():
        r=request.json
        mydb = connect()
        mycursor = mydb.cursor()
        tx="select did,filename,codeid,caseid from data where caseid='%s'"%(r["cid"])
        mycursor.execute(tx)
        e=mycursor.fetchall()
        mydb.close()
        return json.dumps(e)  
@app.route('/forenics/viewtransactiondatasingle', methods=["POST"], strict_slashes=False)
def viewtransactiondatasingle():
        r=request.json
        mydb = connect()
        mycursor = mydb.cursor()
        tx="select *   from transactiondata where did='%s'"%(r["did"])
        mycursor.execute(tx)
        e=mycursor.fetchall()
        mydb.close()
        return json.dumps(e)
@app.route('/forenics/endofall', methods=["POST"], strict_slashes=False)
def endofall():
     import os
     directory_path="static/decrypt/"
     files = os.listdir(directory_path)
     for file in files:
       file_path = os.path.join(directory_path, file)
       if os.path.isfile(file_path):
         os.remove(file_path)
     directory_path="static/download/"
     files = os.listdir(directory_path)
     for file in files:
       file_path = os.path.join(directory_path, file)
       if os.path.isfile(file_path):
         os.remove(file_path)
     directory_path="static/encrypt/"
     files = os.listdir(directory_path)
     for file in files:
       file_path = os.path.join(directory_path, file)
       if os.path.isfile(file_path):
         os.remove(file_path)
     directory_path="static/upload/"
     files = os.listdir(directory_path)
     for file in files:
       file_path = os.path.join(directory_path, file)
       if os.path.isfile(file_path):
         os.remove(file_path)
     print("All files deleted successfully.")
     return 's'

@app.route('/forenics/viewdatabyid', methods=["POST"], strict_slashes=False)
def viewdatabyid():
        r=request.json
        mydb = connect()
        mycursor = mydb.cursor()
        tx="select did,filename,codeid,caseid from data where did in (select did from transactiondata where uid='%s')"%(r["id"])
        mycursor.execute(tx)
        e=mycursor.fetchall()
        mydb.close()
        return json.dumps(e)
if __name__ == '__main__':
    app.run(debug=True)