from flask import Flask, request, render_template, redirect, url_for,jsonify
from flask_mysqldb import MySQL
import smtplib
import random
from email.mime.text import MIMEText
import os
import mysql.connector
from datetime import datetime as rrr
import hashlib
a=""
import datetime 
userid123=""
app = Flask(__name__)

# MySQL Configuration
app.config['MYSQL_HOST'] = 'm2.oci.sandron.co'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'SandronUbuntu@123'
app.config['MYSQL_DB'] = 'mysql-build-002'

otp_storage = {}

UPLOAD_FOLDER = 'uploads/'
UPLOAD_COUNTER_FILE = 'upload_counter.txt'

# Function to read and update the upload counter

def get_and_increment_counter():
    if not os.path.exists(UPLOAD_COUNTER_FILE):
        with open(UPLOAD_COUNTER_FILE, 'w') as f:
            f.write('1')  # Initialize the counter if it doesn't exist
        return 1
    else:
        with open(UPLOAD_COUNTER_FILE, 'r+') as f:
            counter = int(f.read())
            f.seek(0)
            f.write(str(counter + 1))
            return counter + 1
        
def generate_otp(user_name):
    # Generate a 6-digit OTP
    conn = mysql.connection.cursor()
    otp =  str(random.randint(100000, 999999))
    add_employee = ("INSERT INTO otphistroy (UserId, OTP) "
                "VALUES (%s, %s)")
    data_employee = (user_name, otp)
    conn.execute(add_employee,data_employee)
    mysql.connection.commit()
    conn.close()
    return otp

def send_otp_email(email, otp):
    # Email configuration
    sender_email = "r9691171@gmail.com"
    sender_password = "fapo gpbg xqmx fcva"
    # Create the email message
    subject = "Your One-Time Password (OTP)"
    body = f"Your OTP is: {otp}"
    message = MIMEText(body)
    message["Subject"] = subject
    message["From"] = sender_email
    message["To"] = email

    # Connect to the SMTP server (Gmail)
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender_email, sender_password)

        # Send the email
        server.sendmail(sender_email, email, message.as_string())


mysql = MySQL(app)

@app.route('/')
def index():
    return render_template('LOGIN_OTP.html',error = "a")

@app.route("/forgetpass", methods=['GET','POST'])
def forgetpass():
    return render_template("forgetpass.html")

@app.route("/forgotuserid", methods=['GET','POST'])
def forgotuserid():
    return render_template("forgotuserid.html")

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        json_data = request.json
        UserName = json_data['username']
        pwd = json_data['password']
        print(pwd)
        password = hashlib.sha256(pwd.encode()).hexdigest()
        print(password)
        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM aspnetusers WHERE UserName = %s", (UserName,))
        user = cur.fetchone()
        print(user)
        cur.close()
        print(user[10])
        print(user[15])
        if user[10] and user[15] == password:
            email = user[12]
            print(email)
            otp = generate_otp(user[0])
            send_otp_email(email, otp)
            print(user[0])
            return jsonify({"userid": user[0]}), 200
        else:
            error = "Incorrect Username or password"
            return error, 400 

print(a)
@app.route('/otp_login', methods=['GET', 'POST'])
def otp_login():
    if request.method == "POST":
        # Get JSON data from the request
        json_data = request.json
        userid = json_data['userid']
        otp = json_data['otp']
        
        # Fetch the OTP for the user from the database
        cur = mysql.connection.cursor()
        cur.execute("SELECT OTP FROM otphistroy WHERE UserId = %s", (int(userid.strip('"')),))
        stored_otp = cur.fetchone()
        print(stored_otp)
        # Close cursor after fetching data
        cur.close()

        if stored_otp:
            stored_otp = stored_otp[0]  # Extract the OTP value from the tuple
            if otp == str(stored_otp):
                return "OTP verified successfully", 200
            else:
                return "Invalid OTP", 400
        else:
            return "No OTP found for the user", 400

    # If it's a GET request, render the OTP login template
    return render_template('otp_login.html', username=request.args.get("userid"))


@app.route('/homepage', methods=['GET','POST'])
def homepage():

    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM mtddocstatus")   
    data = cur.fetchall()
    cur.close()
    return render_template('home_page.html',data=data)

print(userid123)
@app.route("/uploaddocument", methods=['GET','POST'])
def uploaddocument():
        
        if request.method == "POST":
            upload = request.files.get('pdf')
            
            if upload:
                filename, ext = os.path.splitext(upload.filename)
                app.config['MYSQL_HOST'] = 'm2.oci.sandron.co'
                app.config['MYSQL_USER'] = 'root'
                app.config['MYSQL_PASSWORD'] = 'SandronUbuntu@123'
                app.config['M3042YSQL_DB'] = 'mysql-build-002'
                unique_number = 'f' + str(get_and_increment_counter()).zfill(5) + '-'  # Generate unique number
                unique_numbe1='f' + str(get_and_increment_counter()).zfill(5)
                new_filename = unique_number + upload.filename
                save_path = os.path.join(UPLOAD_FOLDER, new_filename)
                global userid123
                print(userid123)  
                cur = mysql.connection.cursor()
                cur.execute("SELECT Email FROM aspnetusers WHERE id = %s", (userid123,))
                a = cur.fetchone()
                print(a)
                email=a[0]
                date_process=datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                date_process=rrr.strptime(date_process, '%d-%m-%Y %H:%M:%S')
                cur.execute("INSERT INTO mtddocupload(sender_details,UserId,FileUniqueId,UploadDate,FileName,FilePath,source) VALUES('"+email+"','"+userid123+"','"+unique_numbe1+"','"+str(date_process)+"','"+str(new_filename)+"','"+(str(UPLOAD_FOLDER)).replace("\\","/")+"/"+str(new_filename)+"','FILE UPLOAD')")
                mysql.connection.commit()
                upload.save(save_path)
                return "", 201
            return "", 400            
        else:
            return render_template('uploaddocument.html')
            
    
@app.route("/add_user", methods=['GET','POST'])
def add_user():
    return render_template("add_user.html")
@app.route("/save_customer", methods=['GET','POST'])
def save_customer():
    app.config['MYSQL_HOST'] = 'm2.oci.sandron.co'
    app.config['MYSQL_USER'] = 'root'
    app.config['MYSQL_PASSWORD'] = 'SandronUbuntu@123'
    app.config['M3042YSQL_DB'] = 'mysql-build-002'
    print("hello")
    cur = mysql.connection.cursor()
    print("hello")
    print("hello")
    id = request.form.get('Id')
    print("hello")
    iec_number = request.form.get('IECNumber')
    print("hello")
    customer_name = request.form.get('CutomerName')
    gst_number = request.form.get('GSTNumber')
    address1 = request.form.get('Address1')
    address2 = request.form.get('Address2')
    address3 = request.form.get('Address3')
    city = request.form.get('City')
    pincode = request.form.get('Pincode')
    email = request.form.get('Email')
    phone_number = request.form.get('PhoneNumber')
    date_of_registration = request.form.get('DateOfRegistration')
    date_of_renewal = request.form.get('DateOfRenewal')
    validity_start_date = request.form.get('ValidityStartDate')
    validity_end_date = request.form.get('ValidityEndDate')
    next_renewal_date = request.form.get('NextRenewalDate')
    created_date = request.form.get('CreatedDate')
    last_updated = request.form.get('LastUpdated')
    last_updt_comments = request.form.get('LastUpdtComments')
    print(id,iec_number)
    add_employee = ("INSERT INTO mtdcustomer "
                "VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)")

    data_employee = (id,iec_number, customer_name, gst_number, address1, address2, address3, city, pincode, email, phone_number, date_of_registration, date_of_renewal, validity_start_date, validity_end_date, next_renewal_date, created_date, last_updated, last_updt_comments)
    cur.execute(add_employee,data_employee)
    mysql.connection.commit()
    cur.execute("SELECT * FROM mtdcustomer")
    data = cur.fetchall()
    print(data)
    cur.close()
    
    return render_template("add_user.html")

@app.route("/Roles", methods=['GET','POST'])
def Roles():
    return render_template("Roles.html")

@app.route('/linkcustomer')
def linkcustomer():
    return render_template('linkcustomer.html')

@app.route('/linkcustomerbutton')
def linkcustomerbutton():
    return render_template('linkcustomerbutton.html')

@app.route('/add_customer')
def add_customer():
    return render_template('add_customer.html')
@app.route("/save_user", methods=['GET','POST'])
def save_user():
    cur = mysql.connection.cursor()
    def is_username_exists(username):
        cur = mysql.connection.cursor()
        cur.execute("SELECT COUNT(*) FROM aspnetusers WHERE NormalizedUserName = %s", (username,))
        result = cur.fetchone()
        return result[0] > 0
    id = request.form.get('id')
    email = request.form.get('email')
    userid = request.form.get('userid')
    password = request.form.get('password')
    phone_number = request.form.get('PhoneNumber')
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    print(hashed_password)
    userFirmName = request.form.get('userFirmName')
    userFormEmpid = request.form.get('userFormEmpid')
    Name = request.form.get('Name')
    userSystemName = request.form.get('userSystemName')
    username = request.form.get('username')
    role = request.form.get('role')
    if is_username_exists(username):
        return jsonify({"error": "Username already exists"}), 400
    add_employee = ("INSERT INTO aspnetusers "
                "(id,aspnetrolescol,Discriminator, UserId,FullName, UserFirmName, UserFormEmpId, UserName,NormalizedUserName,UserSystemName, Email, PasswordHash,PhoneNumber) "
                "VALUES (%s,%s,%s,%s, %s, %s, %s,%s,%s,%s, %s, %s,%s)")

# Define the values to be inserted into the specified columns
    data_employee = (id,role,role, userid,Name, userFirmName, userFormEmpid, username,username,userSystemName,email, hashed_password,phone_number)
    cur.execute(add_employee,data_employee)
    mysql.connection.commit()
    cur.execute("SELECT * FROM mtdcustomer")
    data = cur.fetchall()
    print(data)
    cur.close()
    return render_template("add_customer.html")

if __name__ == '__main__':

    app.run(use_reloader = True,  debug=True)
