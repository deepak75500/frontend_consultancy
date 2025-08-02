import datetime
from datetime import datetime as rrr
import os
def is_scanned_pdf(pdf_path):
    print(pdf_path)
    doc = fitz.open(pdf_path)
    for page_num in range(len(doc)):
        page = doc.load_page(page_num)
        text = page.get_text()
        if len(text.strip()) == 0:
            return True  
    return False


import mysql.connector
import yaml
import fitz
import datetime 
from datetime import date
import smtplib
from email.message import EmailMessage
import shutil
data_yaml=""
with open("/home/shiva/Documents/GitHub/consultancy/Untitled-1.yaml",'r') as file:
     data_yaml=yaml.safe_load(file)
     data_yaml=data_yaml['fileupload_validation_1']
     print(data_yaml)


from email.message import EmailMessage
import smtplib         
files=0
conn = mysql.connector.connect(
    host=data_yaml["database_host"],
    user=data_yaml["database_user"],
    password=data_yaml["database_password"],
    database=data_yaml["database_name"]
)
cursor = conn.cursor(buffered=True)

months = {
    'jan': 1,
    'feb': 2,
    'mar': 3,
    'apr': 4,
    'may': 5,
    'jun': 6,
    'jul': 7,
    'aug': 8,
    'sep': 9,
    'oct': 10,
    'nov': 11,
    'dec': 12
}

useName=data_yaml["username"]
passWord=data_yaml["password"]
def  pdf_to_json_check(filePath,filePat,file_name):
                date_process=datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                date_process=rrr.strptime(date_process, '%d-%m-%Y %H:%M:%S')
                
                if file_name.lower().endswith('.pdf') and file_name not in os.listdir(data_yaml["process_file_settle"]) and  file_name not in os.listdir(data_yaml["not_process_settle"]) and file_name not in os.listdir(data_yaml["to_save_pdf"]):
                        filePath = os.path.join(data_yaml["to_save_pdf"], file_name)
                        v=data_yaml["to_save_pdf"]+"\\"+file_name
                        attachments_found = True
                        if not os.path.isfile(filePath):
                        
                            
                            status="pdf"
                            rr=".pdf"
                            date_process=datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                            date_process=rrr.strptime(date_process, '%d-%m-%Y %H:%M:%S')
                            add_employee = "update  mtddocupload set Status='"+status+"',DocumentExtension='"+rr+"',ValidationDate='"+str(date_process)+"' where FileName='"+file_name+"'"
                            rr=".pdf"
                            
                            cursor.execute(add_employee)
                            conn.commit()

                            if is_scanned_pdf(filePath):
                                    add_employee ="UPDATE mtddocupload SET FilePath='"+"',ValidationDate='"+str(date_process)
                                    a="' WHERE FileName='"+file_name+"'"
                                    add_employee=add_employee+data_yaml["scanned"]+a
                                    print(add_employee)
                                    cursor.execute(add_employee)
                                    conn.commit()
                                    add_employee ="UPDATE mtddocupload SET Status='"
                                    a="' WHERE FileName='"+file_name+"'"
                                    add_employee=add_employee+"scanned"+a
                                    print(add_employee)
                                    cursor.execute(add_employee)
                                    conn.commit()
                                    shutil.copy(filePath,data_yaml["scanned"])
                                    os.remove(filePath)
                            else:
                                add_employee = ("INSERT INTO mtddocevents(DocRecDateTime,DocFolder,DocFIleName) " 
                                            "VALUES (%s,%s,%s)")
                                aw="select UploadDate from mtddocupload where FileName='"+file_name+"'"
                                cursor.execute(aw)
                                aw=cursor.fetchone()[0]
                                datetime_obj = rrr.strptime(aw, '%d-%m-%Y %H:%M:%S')
                                data_employee = (datetime_obj,v,file_name)
                                cursor.execute(add_employee,data_employee)
                                conn.commit()
                                add_employee = ("INSERT INTO mtddocstatus(DocDt,Doc_Status,DocName,LastUpdate) " 
                                            "VALUES (%s,%s,%s,%s)")
                                datetime_obj = rrr.strptime(aw, '%d-%m-%Y %H:%M:%S')
                                data_employee = (datetime_obj,status,file_name,date_process)
                                cursor.execute(add_employee,data_employee)
                                conn.commit()
                                shutil.copy(filePath,data_yaml["to_save_pdf1"])
                                os.remove(filePath)
                                
                        else:
                            status="repeated file"
                            print(status)
                            rr=".pdf"

                            add_employee = "update  mtddocupload set Status='"+status+"',DocumentExtension='"+rr+"',ValidationDate='"+str(date_process)+"' where FileName='"+file_name+"'"
                            rr=".pdf"
                            cursor.execute(add_employee)
                            conn.commit()
                            data_employee = (rr)
                           
                elif file_name not in os.listdir(data_yaml["process_file_settle"]) and  file_name not in os.listdir(data_yaml["not_process_settle"]) and file_name not in os.listdir(data_yaml["to_save_various_files"]) :
                    filePath = os.path.join(data_yaml["to_save_various_files"], file_name)
                    v=data_yaml["to_save_various_files"]+file_name
                    attachments_found = True
                    if not os.path.isfile(filePath):
             
                    
                        arrr=file_name
                        p=int(arrr.find("."))
                        status=arrr[p+1:len(arrr)]
                        date_process=datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                        date_process=rrr.strptime(date_process, '%d-%m-%Y %H:%M:%S')
                        add_employee = "update mtddocupload set Status='"+status+"',DocumentExtension='"+status+"',ValidationDate='"+str(date_process)+"' where FileName='"+file_name+"'"
                        cursor.execute(add_employee)
                        conn.commit()
                   

folder_path ="C:\\Users\\Deepa\\OneDrive\\Desktop\\aa\\file_upload"
print(folder_path)
files = os.listdir(folder_path)
print(os.listdir())
for file_name in files:
    filePath = os.path.join(folder_path, file_name)
    pdf_to_json_check(filePath,filePath,file_name)
    break