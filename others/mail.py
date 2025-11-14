from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import smtplib 
import zipfile
import psycopg2
import pandas as pd
import os
from datetime import datetime
db_db = os.environ.get('db_db')
db_user = os.environ.get('db_user')
db_pwd = os.environ.get('db_pwd')
db_host = os.environ.get('db_host')
db_port = os.environ.get('db_port')
to_addr = os.environ.get('to_addr').split(',')
cc_addr = os.environ.get('ccaddr').split(',')
week_number = datetime.now().isocalendar()[1]
year_number = datetime.now().isocalendar()[0]
server_name = os.environ.get('server_name')
port = os.environ.get('imap_port')
mail_pwd = os.environ.get('mail_pwd')
mail_user = os.environ.get('mail_user')
from_addr = os.environ.get('mail_from')
conn = psycopg2.connect(database = db_db , user = db_user , password = db_pwd , host = db_host, port = db_port)   
cursor = conn.cursor()

def mail():
            cursor.execute("SELECT url_status, user_name, pass_word, supply_on, supply_chain, demand, delivery_schedule, download , ondate\
            FROM validation WHERE DATE(ondate) = CURRENT_DATE")
            res = cursor.fetchall()
            res_pd =  pd.DataFrame(res , columns =  ['URL' , 'USERNAME' , 'PASWWORD' , 'SUPPLYON' , 'SUPPLYCHAIN' , 'DEMAND' , 'DELIVERY_SCHEDULE' ,'DATA' ,'ONDATE'])
            res_pd['ONDATE'] =  pd.to_datetime(res_pd['ONDATE']).dt.tz_localize('UTC').dt.tz_convert('Asia/Kolkata')              
            res_pd.to_csv(r'D:\Supplyon\supplyon\from_supplyon\Report.csv' , index= False)
            def zip_directory(folder_path, output_path):
                    with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
                            for root, dirs, files in os.walk(folder_path):
                                    for file in files:
                                            file_path = os.path.join(root, file)
                                            zipf.write(file_path, os.path.relpath(file_path, folder_path))
            folder_to_zip = r'D:\Supplyon\supplyon\from_supplyon'
            zip_filename = r'D:\Supplyon\zip\supplyon_report.zip'
            zip_directory(folder_to_zip, zip_filename)
            source_folder1 = r'D:\Supplyon\supplyon\from_supplyon'
            for root, dirs, files in os.walk(source_folder1):
                    for file in files:
                            file_path = os.path.join(root, file)
            if '.xlsx' or '.csv' in file_path:
                    subject = "Reg : SupplyOn Report"
                    body = """<!DOCTYPE html>
                            <html lang="en">
                            <head>
                            <meta charset="UTF-8">
                            <meta name="viewport" content="width=device-width, initial-scale=1.0">
                            <title>Welcome To MailBox </title>
                            <style>
                                    body {
                                    font-family: Arial, sans-serif;
                                    background-color: #f4f4f4;
                                    margin: 0;
                                    padding: 0;
                                    color: #333;
                                    }
                                    .email-container {
                                    background-color: #ffffff;
                                    padding: 20px;
                                    margin: 20px auto;
                                    max-width: 600px;
                                    border: 1px solid #ddd;
                                    border-radius: 5px;
                                    }

                                    .header {
                                    background-color: #4CAF50;
                                    color: white;
                                    padding: 10px;
                                    text-align: center;
                                    border-radius: 5px 5px 0 0;
                                    }

                                    .content {
                                    padding: 20px;
                                    }

                                    .footer {
                                    background-color: #f4f4f4;
                                    color: #666;
                                    text-align: center;
                                    padding: 10px;
                                    font-size: 12px;
                                    border-top: 1px solid #ddd;
                                    border-radius: 0 0 5px 5px;
                                    }
                            </style>
                            </head>
                            <body>
                            <div class="email-container">
                                    <div class="header">
                                    <h1>Welcome to IT Service!</h1>
                                    </div>
                                    <div class="content">
                                    <caption>Sir/Madam,</caption><br>
                                            <p> This is common mail report for updation of SupplyON Report </p><br>
                                    </div>
                                    <div class="content">
                                    <div class="row">
                                    <div class="col-12">
                                            <caption>Note:</caption>
                                            <ul class="ms-0">
                                            <li>This is an autogenerated mail. Please do not respond to this.</li>
                                            </ol>
                                    </div>
                                    </div>
                                    <div class="footer">
                                    <p>&copy; 2025 LGB. All rights reserved.</p>
                                    </div>
                            </div>
                            </body>
                            </html>"""
                    message = MIMEMultipart()
                    message["From"] = from_addr
                    message["To"] = ','.join(to_addr)
                    message["Cc"] = ','.join(cc_addr)
                    message["Subject"] = subject
                    message.attach(MIMEText(body, "html"))
                    with open(zip_filename, "rb") as attachment:
                            part = MIMEBase("application", "octet-stream")
                            part.set_payload(attachment.read())
                    encoders.encode_base64(part)
                    part.add_header(
                            "Content-Disposition",
                            f"attachment; filename= {os.path.basename(zip_filename)}",)
                    message.attach(part)
                    text = message.as_string()
                    all_rec = to_addr + cc_addr
                    with smtplib.SMTP(server_name, port) as server:
                            server.starttls() 
                            server.login(mail_user, mail_pwd)
                            server.sendmail(from_addr, all_rec , text)
                            server.quit()
mail()
