from selenium import webdriver
from selenium.webdriver.common.by import By
import time , os , requests , shutil , psycopg2
import pandas as pd
from selenium.common.exceptions import NoSuchElementException
from datetime import datetime
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains 
from selenium.webdriver.support.expected_conditions import visibility_of_element_located as ve
from selenium.webdriver.chrome.service import Service
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import smtplib
import zipfile
from dotenv import load_dotenv
load_dotenv()
url  = os.environ.get('url') 
username = os.environ.get('portal_user')
password = os.environ.get('portal_pwd')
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
Options = webdriver.ChromeOptions()
#Options.add_argument("--incognito")
#Options.add_argument("--disable-extensions")
Options.add_argument('--ignore-certificate-errors')
Options.add_argument('--ignore-ssl-errors')
#Options.add_argument('--headless')
#Options.add_argument('--no--sandbox')
#Options.add_argument('--disable-dev-shm-usage')
download_dir = r"D:\Supplyon\supplyon\from_supplyon"
Options.add_experimental_option("prefs", {
    "download.default_directory": download_dir, 
    "download.prompt_for_download": False,
    "directory_upgrade": True,
    "savefile.default_directory": download_dir
})
Options.add_experimental_option("excludeSwitches",["enable-automation"])
Options.page_load_strategy = 'normal'
import os
#print(os.path.abspath(ChromeDriverManager().install()))
driver = webdriver.Chrome(service = Service(ChromeDriverManager().install()), options = Options)
driver.maximize_window()
driver.delete_all_cookies()
#Check weather url valid or not 
class BMWsupplyon():
    res = cursor.execute("SELECT * FROM supplyon where to_char(created_at,'yyyy-mm-dd') = to_char(now(),'yyyy-mm-dd')")
    res = cursor.fetchall()
    if cursor.rowcount > 0:
        cursor.close()
    else:
        def check_database_connection():
                global val_db , oe , conn
                try:
                    conn = conn
                    val_db = "Database valid"  
                    return True
                except psycopg2.OperationalError as oe:
                    oe = oe
                    db = "INSERT INTO public.validation(db_status) VALUES ('"+oe+"')"
                    cursor.execute(db)
                    conn.commit()
                    return False
        check_database_connection()
        time.sleep(4)
        def check_url_validity(url):
            try:
                response = requests.head(url)
                return response.status_code == 200
            except requests.ConnectionError:
                return False
        check_url_validity(url)
        time.sleep(10)
        def get_url():
             global val_url , not_valid_url
             try:
                driver.get(url)
                val_url = "Url Valid"
                return True
             except Exception as e_url:
                not_valid_url = 'Could Not Find Url'
                url_check = "INSERT INTO public.validation( db_status, url_status  ) VALUES ('"+oe+"' , '"+not_valid_url+"')"
                cursor.execute(url_check)
                conn.commit()
                return False
        get_url()
        time.sleep(15)
        def user_name():
            global val_un , not_valid_user
            try:    
                driver.find_element(By.NAME,"j_username").send_keys(username)
                time.sleep(2)
                val_un = "username valid"
                return True
            except NoSuchElementException:
                driver.save_screenshot(r'D:\Supplyon\error_images\user_issue.png')
                import user_issue
                exit()
        user_name()
        time.sleep(10)
        # Password Validation
        def pass_word():
            global val_pwd 
            try:
                driver.find_element(By.ID,"j_password").send_keys(password)
                time.sleep(2)
                val_pwd = "Password Valid"
                return True
            except NoSuchElementException:
                driver.save_screenshot(r'D:\Supplyon\error_images\pwd_issue.png')
                import password_issue
                return False
        pass_word()
        time.sleep(15)
        # Submit login
        def submit():
            try:
                driver.find_element(By.ID,"j_submit").click()
                print("Logged")
                return True
            except Exception as e:
                driver.save_screenshot(r'D:\Supplyon\error_images\login_issue.png')
                import password_issue
                return False
        submit()
        time.sleep(20)
        # Select supply on
        def supplyon():
            global val_supplyon
            try: 
                time.sleep(1)
                driver.find_element(By.CLASS_NAME,"spinfakelink").click()
                print("supplyon")
                val_supplyon = "OK"
                return True
            except Exception as e:
                driver.save_screenshot(r'D:\Supplyon\error_images\webpage_issue.png')
                import webpage_issue
                exit()
                driver.close()
                return False
        supplyon()
        time.sleep(15)
        #  Select Supply chain
        def supply_chain():
            global val_supplychain , not_supplychain
            try:
                driver.find_element(By.LINK_TEXT,"Supply Chain Collaboration").click()
                val_supplychain = 'OK'
                return True
            except Exception as e:
                driver.save_screenshot(r'D:\Supplyon\error_images\webpage_issue.png')
                import webpage_issue
                exit()
              
        supply_chain()
        time.sleep(18)      
        # Select Demand              
        def sel_demand():
            global demand              
            try:                           
                driver.find_element(By.XPATH,'/html/body/div[1]/div[2]/div[1]/div/div/div[2]/nav[1]/div[1]/div[2]/div').click()
                print('Demand')
                demand = "OK"
                return True
            except Exception as e :
                driver.save_screenshot(r'D:\Supplyon\error_images\webpage_issue.png')
                import webpage_issue
                exit()
              
        sel_demand()
        time.sleep(9)
        # Select Delivery 
        def del_instr():
            try:
                global sel_del
                driver.find_element(By.PARTIAL_LINK_TEXT,'Delivery Instructions').click()
                print('select delivery')
                sel_del = "OK"
                return True
            except Exception as e :
                driver.save_screenshot(r'D:\Supplyon\error_images\webpage_issue.png')
                import webpage_issue
                exit()
        del_instr()
        time.sleep(10)
        #  Select All rows
        def select_rows(): 
            try:
                driver.find_element(By.XPATH,"/html/body/div[1]/div[2]/div[2]/div/div[2]/div/div/div[2]/div[2]/div/div/div[1]/div/div/div[2]/div[2]/div[1]/div[1]/div[1]/div/div[3]/div/span/input").click()
                print("rows selected")
                return True
            except Exception as e:
                driver.save_screenshot(r'D:\Supplyon\error_images\webpage_issue.png')
                import webpage_issue
                exit()
        select_rows()
        time.sleep(5)
        #  Click Download button
        def click_download():
            try:    
                driver.find_element(By.XPATH,'/html/body/div[1]/div[2]/div[2]/div/div[2]/div/div/div[2]/div[1]/div[1]/button[1]').click()
                return True
            except Exception as e:
                driver.save_screenshot(r'D:\Supplyon\error_images\webpage_issue.png')
                import webpage_issue
                exit()
        click_download()
        time.sleep(2)
        #  Using Hover Click download delivery schedules & lgb to download data
        def click_lgb():
            global data
            try: 
                time.sleep(2)                         
                element = driver.find_element(By.XPATH,"/html/body/div[3]/ul/li[2]/div/span")
                actions = ActionChains(driver)
                actions.move_to_element(element).perform()
                c_lgb = driver.find_element(By.XPATH,"//span[contains(.,\'LGB\')]")
                driver.execute_script("arguments[0].click();", c_lgb)
                time.sleep(30)
                print('lgb clicked')
                data = "Downloaded"
                time.sleep(20)
                return True
            except Exception as e:
                driver.save_screenshot(r'D:\Supplyon\error_images\webpage_issue.png')
                import webpage_issue
                exit()
        click_lgb()
        time.sleep(5)
        # Logged Out             
        def log_out(): 
            try:
                driver.find_element(By.LINK_TEXT,"Log Out").click()
            except Exception as e:
                driver.save_screenshot(r'D:\Supplyon\error_images\webpage_issue.png')
                import webpage_issue
                exit()
                driver.close()
                return False
        log_out()
        time.sleep(5)
        driver.close()
        def insert_validation():
                query_valid = "INSERT INTO validation( url_status, user_name, pass_word, supply_on, supply_chain,\
                        demand,delivery_schedule,download,db) VALUES ('"+val_url+"','"+val_un+"' , '"+val_pwd+"' , \
                        '"+val_supplyon+"' ,'"+val_supplychain+"','"+demand+"', '"+sel_del+"','"+data+"','"+val_db+"')"
                cursor.execute(query_valid)
                conn.commit()
        insert_validation()
        # Insert Datalivery date
        def insert_data():
            source_folder =  r"D:\Supplyon\supplyon\from_supplyon"
            files = os.listdir(source_folder)
            for file in files:
                if file.endswith('.xlsx'):
                    file_path = os.path.join(source_folder, file)
                    df = pd.read_excel(file_path)
                    df.columns = df.columns.str.lower()
                    df_pd = pd.DataFrame(df)
                    df.columns = df.columns.str.replace('.','')
                    df.columns = df.columns.str.replace('/','')
                    df.columns = df.columns.str.replace('(','')
                    df.columns = df.columns.str.replace(')','')
                    df.columns = df.columns.str.replace('number','no')
                    df.columns = df.columns.str.replace(' ','_')
                    df.columns = df.columns.str.replace('-','_')
                    df.columns = df.columns.to_list()
                    dfinsert = df.fillna('')
                    dfinsert = dfinsert.replace({pd.NaT : None})
                # dfinsert = dfinsert.apply(pd.to_datetime, errors='ignore')
                    for index , row in dfinsert.iterrows():
                        query = "INSERT INTO public.supplyon(buyer_id, supplier_id,message_date,org_name_customer, \
                                buyer_plant_id,plant_name,warehouse, buyer_article_no, article_description,\
                                    order_no,  delivery_date, delivery_quantity,creation_date) \
                                VALUES ('"+str(row['buyer_id'])+"',"+str(row['supplier_id'])+",'"+str(row['message_date'])+"',\
                                    '"+str(row['org_name_customer'])+"','"+str(row['buyer_plant_id'])+"','"+str(row['plant_name'])+"','"+str(row['warehouse'])+"',\
                                    '"+str(row['buyer_article_no'])+"','"+str(row['article_description'])+"',\
                                    '"+str(row['order_no'])+"', '"+str(row['delivery_date'])+"','"+str(row['delivery_quantity'])+"',\
                                '"+str(row['creation_date'])+"')"
                        cursor.execute(query)
                        conn.commit()  
                        # Updation 
            cursor.execute('''SELECT id , delivery_date FROM public."supplyon" where delivery_date  ~ '^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$' 
                and DATE(created_at) = CURRENT_DATE ''')
            res = cursor.fetchall()
            res_pd = pd.DataFrame(res,columns=['id','delivery_date'])
            con2 =  pd.to_datetime(res_pd['delivery_date'])
            res_pd['delivery_week_no'] =  con2.dt.strftime('%V')
            for  index , row in res_pd.iterrows():
                query1 = "UPDATE public.supplyon SET delivery_week_no = ("+row['delivery_week_no']+") where  id = '"+str(row['id'])+"'"
                cursor.execute(query1)  
                conn.commit()
            cursor.execute('''SELECT created_at,year FROM public."supplyon" where DATE(created_at) = CURRENT_DATE ''')
            res = cursor.fetchall()
            res_pd1 = pd.DataFrame(res,columns = ['created_at' , 'year'])
            res_pd1['created_at'] = pd.to_datetime(res_pd1['created_at'])
            res_pd1['created_at_week_no'] = res_pd1['created_at'].dt.isocalendar().week
            res_pd1['year'] = res_pd1['created_at'].dt.year 
            for index, row in res_pd1.iterrows():
                query2 = "UPDATE public.supplyon SET (created_at_week_no,year) = ('"+str(row["created_at_week_no"])+"' , '"+str(row['year'])+"')\
                where  DATE(created_at) = CURRENT_DATE and created_at_week_no is null"
                cursor.execute(query2)  
                conn.commit()
        insert_data()
        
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

        def move_files(src_folder1, src_folder2, dest_folder):
            now = datetime.now()
            day_no = now.strftime("%j") 
            week_no = now.strftime("%U") 
            year = now.strftime("%Y")
            new_folder_name = f"day_{day_no}_week_{week_no}_year_{year}"
            new_dest_folder = os.path.join(dest_folder, new_folder_name)
            if not os.path.exists(new_dest_folder):
                os.makedirs(new_dest_folder)
            for filename in os.listdir(src_folder1):
                src_path = os.path.join(src_folder1, filename)
                if os.path.isfile(src_path):
                    shutil.move(src_path, os.path.join(new_dest_folder, filename))
                    print(f"Moved: {src_path} to {new_dest_folder}")
            for filename in os.listdir(src_folder2):
                src_path = os.path.join(src_folder2, filename)
                if os.path.isfile(src_path):
                    shutil.move(src_path, os.path.join(new_dest_folder, filename))
                    print(f"Moved: {src_path} to {new_dest_folder}")
        source_folder1 = r'D:\Supplyon\supplyon\from_supplyon'
        source_folder2 = r'D:\Supplyon\zip'
        destination_folder = r'D:\Supplyon\supplyon\supplyon'
        move_files(source_folder1, source_folder2, destination_folder)

if __name__ == '__main__' :
        obj = BMWsupplyon()
        cursor.close()