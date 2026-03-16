# import flask
from flask import *
import os
from flask_cors import CORS

# importing pymysql
import pymysql
import pymysql.cursors

# CORS stands for cross origin resource sharing

# initialize the flask app
app = Flask(__name__)
CORS(app)


# configure the location to where your product images will be saved on your application
app.config["UPLOAD_FOLDER"] = "static/images"

# define the route for thne correspondng web application function
@app.route("/api/signup", methods = ['POST'])

# function corresponding to the route
def signup():
    # getting user inputs
    username = request.form['username']
    password = request.form['password']
    email = request.form['email']
    phone = request.form['phone']
    # establishing a connection to our database
    connection = pymysql.connect (user= 'jeankariuki', host= 'mysql-jeankariuki.alwaysdata.net', password= 'modcom1234', database= 'jeankariuki_dumasokogarden')
    # defining the cursor
    cursor = connection.cursor()
    # sql query to insert data into the database
    sql = "insert into users(username, password, email, phone) values (%s, %s, %s, %s)"
    # defining the data to replace thne placeholders
    data = (username, password, email, phone)
    # execute the sql query
    cursor.execute(sql, data)
    # commiting changes to tha database
    connection.commit()
    return jsonify ({'success': 'Thank you for signing up'})





# creating a route
@app.route("/api/signin", methods = ['POST'])
# defining the function
def signin():
    # getting user inputs
    email = request.form['email']
    password = request.form['password']
    # Establishing connection to the database
    connection = pymysql.connect(user='jeankariuki',  host='mysql-jeankariuki.alwaysdata.net', password='modcom1234', database='jeankariuki_dumasokogarden')
    # Define the cursor
    cursor = connection.cursor(pymysql.cursors.DictCursor)
    # Create the sql query to select user info
    sql = "select * from users where email = %s and password = %s"
    # defining the data
    data = (email, password)
    # Execute the sql query
    cursor.execute(sql,data)
    # checking the number of rows returned after query execution
    count = cursor.rowcount
    # if condition to check for zero rows returned
    if count == 0:
        return jsonify({"message" : "Signin Failed"})
    else:
        # cursor fetches one row normally the first row
        user = cursor.fetchone()
    # return a response to user
    return jsonify ({"message" : "Signin Successful", "user" : user})
    



    
# below is the route for adding products
@app.route("/api/add_product", methods = ['POST'])
def Addproducts():
    if request.method == "POST":
        # Extract the data entered on the form
        product_name = request.form["product_name"]
        product_description = request.form["product_description"]
        product_cost = request. form["product_cost"]
        # for the product photo we shall fetch it from files
        product_photo = request.files["product_photo"]

        # extract the file of the product photo
        filename = product_photo.filename

        # by use of the os module we can extract the file path where the image is currently saved/ defining the photo's file path
        photo_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)

        # Save the product photo image into the new location/ saving the filepath
        product_photo.save(photo_path)

        # Print them out to test whether you are receiving the details sent with the request
        
        # establish a connection
        connection = pymysql.connect(host = 'mysql-jeankariuki.alwaysdata.net', user = 'jeankariuki', password = 'modcom1234', database = 'jeankariuki_dumasokogarden')

        # Create a cursor to execute the query
        cursor = connection.cursor()

        # create the sql query
        sql= "insert into product_details (product_name, product_description, product_cost, product_photo) values (%s, %s, %s, %s)"

        # Create a tuple that will hold the data from the form which are currenly held onto the different variables declared
        data = (product_name, product_description, product_cost, filename)

        # use the cursor to execute the sql as you replace the placeholders with thw actual data
        cursor.execute(sql,data)

        # Commit the changes to the database
        connection.commit()


        return jsonify({"message" : "Product added successfully"})
    




# get_product_details api
# Defining the route
@app.route("/api/get_product_details")
# define the corresponding web application function
def get_product_details():
    # Establish a connection to the database
    connection = pymysql.connect (user='jeankariuki', host='mysql-jeankariuki.alwaysdata.net',password='modcom1234', database='jeankariuki_dumasokogarden')
    # defining the cursor
    cursor = connection.cursor(pymysql.cursors.DictCursor)
    # Defining the sql query
    sql = "select * from product_details"
    # we do not define the data as the data already exists
    # execute the sql query
    cursor.execute(sql)
    # we do not commit the changes as the data already exists
    # fetching all rows retrieved by the sql query
    product_details = cursor.fetchall()
    # closing the database connection
    connection.close()
    # return a response to the user
    return jsonify (product_details)





# Mpesa Payment Route/Endpoint 
import requests        
import datetime
import base64
from requests.auth import HTTPBasicAuth

@app.route('/api/mpesa_payment', methods=['POST'])
def mpesa_payment():
    if request.method == 'POST':
        amount = request.form['amount']
        phone = request.form['phone']
        # GENERATING THE ACCESS TOKEN
        # create an account on safaricom daraja
        consumer_key = "GTWADFxIpUfDoNikNGqq1C3023evM6UH"
        consumer_secret = "amFbAoUByPV2rM5A"

        api_URL = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"  # AUTH URL
        r = requests.get(api_URL, auth=HTTPBasicAuth(consumer_key, consumer_secret))

        data = r.json()
        access_token = "Bearer" + ' ' + data['access_token']

        #  GETTING THE PASSWORD
        timestamp = datetime.datetime.today().strftime('%Y%m%d%H%M%S')
        passkey = 'bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919'
        business_short_code = "174379"
        data = business_short_code + passkey + timestamp
        encoded = base64.b64encode(data.encode())
        password = encoded.decode('utf-8')

        # BODY OR PAYLOAD
        payload = {
            "BusinessShortCode": "174379",
            "Password": "{}".format(password),
            "Timestamp": "{}".format(timestamp),
            "TransactionType": "CustomerPayBillOnline",
            "Amount": "1",  # use 1 when testing
            "PartyA": phone,  # change to your number
            "PartyB": "174379",
            "PhoneNumber": phone,
            "CallBackURL": "https://modcom.co.ke/api/confirmation.php",
            "AccountReference": "account",
            "TransactionDesc": "account"
        }

        # POPULAING THE HTTP HEADER
        headers = {
            "Authorization": access_token,
            "Content-Type": "application/json"
        }

        url = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"  # C2B URL

        response = requests.post(url, json=payload, headers=headers)
        print(response.text)
        return jsonify({"message": "Please Complete Payment in Your Phone and we will deliver in minutes"})




# run the app
# app.run(debug=True)