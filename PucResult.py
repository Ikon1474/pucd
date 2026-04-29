import time
import oracledb
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import NoSuchElementException

v_process_user = 'U2'

oracledb.init_oracle_client(lib_dir=r"D:\app\udaykumard\product\instantclient_23_6")
conn = oracledb.connect(user='RESULT', password='LOCALDEV', dsn='192.168.15.196:1521/orcldev')
cur = conn.cursor()

str_dataslot = "SELECT PROCESS_USER, START_VAL, END_VAL FROM DATASLOTS_VAL_USER WHERE PROCESS_USER = '"+v_process_user+"'"
cur.execute(str_dataslot)
res_dataslot = cur.fetchall()

start_sno = res_dataslot[0][1]
end_sno = res_dataslot[0][2]

Sno = start_sno

driver = webdriver.Chrome()
driver.maximize_window()

str_Jeeappno = "SELECT SNO, ADMNO, HTNO FROM I_PUC_RES_25 WHERE EXAMNAME = 'PUC-2' AND PROCESS_STATUS = 'P' AND HTNO IS NOT NULL AND SNO >= '"+str(start_sno)+"' AND  SNO <='"+str(end_sno)+"' ORDER BY SNO"
cur.execute(str_Jeeappno)
res = cur.fetchall()

for row in res:
    v_ADMNO = row[1]
    v_HTNO = row[2]

    try:  
        driver.get('https://karresults.nic.in/slpufirst25_1.asp')
    
        Reg_number = driver.find_element(By.ID, "reg")
        Reg_number.send_keys(v_HTNO)

        slect_subject = Select(driver.find_element(By.ID, "ddlsub"))
        slect_subject.select_by_value('S')
        
        submit_button = driver.find_element(By.XPATH,'/html/body/div[2]/div[2]/div[1]/form/button')
        submit_button.click()

        NAME_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[1]/table/tbody/tr[1]/td[2]/span').text
        REGNO_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[1]/table/tbody/tr[2]/td[2]/span').text
        
        PartA_SUB1_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[2]/table/tbody/tr[2]/td[1]').text
        PartA_TH_Marks1_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[2]/table/tbody/tr[2]/td[2]').text
        PartA_Prac_Int_Marks1_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[2]/table/tbody/tr[2]/td[3]').text
        PartA_Total_Marks1_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[2]/table/tbody/tr[2]/td[4]').text

        PartA_SUB2_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[2]/table/tbody/tr[3]/td[1]').text
        PartA_TH_Marks2_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[2]/table/tbody/tr[3]/td[2]').text
        PartA_Prac_Int_Marks2_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[2]/table/tbody/tr[3]/td[3]').text
        PartA_Total_Marks2_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[2]/table/tbody/tr[3]/td[4]').text

        PartA_Total_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[2]/table/tbody/tr[4]/td[2]/span').text

        PartB_SUB1_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[3]/table/tbody/tr[2]/td[1]').text
        PartB_TH_Marks1_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[3]/table/tbody/tr[2]/td[2]').text
        PartB_Prac_Int_Marks1_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[3]/table/tbody/tr[2]/td[3]').text
        PartB_Total_Marks1_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[3]/table/tbody/tr[2]/td[4]').text

        PartB_SUB2_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[3]/table/tbody/tr[3]/td[1]').text
        PartB_TH_Marks2_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[3]/table/tbody/tr[3]/td[2]').text
        PartB_Prac_Int_Marks2_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[3]/table/tbody/tr[3]/td[3]').text
        PartB_Total_Marks2_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[3]/table/tbody/tr[3]/td[4]').text

        PartB_SUB3_v = driver.find_element(By.XPATH,     '/html/body/div[2]/div[3]/table/tbody/tr[4]/td[1]').text
        PartB_TH_Marks3_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[3]/table/tbody/tr[4]/td[2]').text
        PartB_Prac_Int_Marks3_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[3]/table/tbody/tr[4]/td[3]').text
        PartB_Total_Marks3_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[3]/table/tbody/tr[4]/td[4]').text

        PartB_SUB4_v = driver.find_element(By.XPATH,     '/html/body/div[2]/div[3]/table/tbody/tr[5]/td[1]').text
        PartB_TH_Marks4_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[3]/table/tbody/tr[5]/td[2]').text
        PartB_Prac_Int_Marks4_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[3]/table/tbody/tr[5]/td[3]').text
        PartB_Total_Marks4_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[3]/table/tbody/tr[5]/td[4]').text

        PartB_Total_v = driver.find_element(By.XPATH,'/html/body/div[2]/div[3]/table/tbody/tr[6]/td[2]/span').text

        Total_Max_Marks_v = driver.find_element(By.XPATH,'/html/body/div[2]/table/tbody/tr[1]/td[2]').text
        Total_Obt_Marks_v = driver.find_element(By.XPATH,'/html/body/div[2]/table/tbody/tr[2]/td[2]').text
        Final_Result_v = driver.find_element(By.XPATH,'/html/body/div[2]/table/tbody/tr[3]/td[2]').text
        
        insert_res = \
                "INSERT INTO O_PUC_RES_25 (NAME, ADMNO, HTNO, PART_A_SUB1, PART_A_TH_MARKS1, PART_A_PRACT_INT_MARKS1,PART_A_TOTAL_MARKS1, PART_A_SUB2,PART_A_TH_MARKS2, PART_A_PRACT_INT_MARKS2, PART_A_TOTAL_MARKS2, PART_A_TOTAL, \
                PART_B_SUB1, PART_B_TH_MARKS1, PART_B_PRACT_INT_MARKS1, PART_B_TOTAL_MARKS1, PART_B_SUB2,PART_B_TH_MARKS2,PART_B_PRACT_INT_MARKS2, PART_B_TOTAL_MARKS2, PART_B_SUB3,PART_B_TH_MARKS3, \
                PART_B_PRACT_INT_MARKS3,PART_B_TOTAL_MARKS3,PART_B_SUB4,PART_B_TH_MARKS4,PART_B_PRACT_INT_MARKS4,PART_B_TOTAL_MARKS4,PART_B_TOTAL, TOTAL_MAX_MARKS,TOTAL_OBTAINED_MARKS, \
                FINAL_RESULT, CREATEDDATE) \
                VALUES ('"+ str(NAME_v) +"', '"+ str(v_ADMNO) +"', '"+ str(REGNO_v) +"','"+ PartA_SUB1_v +"', '"+ str(PartA_TH_Marks1_v)+"', '"+ str(PartA_Prac_Int_Marks1_v)+"','"+ str(PartA_Total_Marks1_v) +"', \
                '"+ PartA_SUB2_v +"', '"+ str(PartA_TH_Marks2_v)+"', '"+ str(PartA_Prac_Int_Marks2_v)+"','"+ str(PartA_Total_Marks2_v) +"', '"+ str(PartA_Total_v)+"' , \
                '"+ PartB_SUB1_v +"', '"+ str(PartB_TH_Marks1_v)+"', '"+ str(PartB_Prac_Int_Marks1_v)+"','"+ str(PartB_Total_Marks1_v) +"',  \
                '"+ PartB_SUB2_v +"', '"+ str(PartB_TH_Marks2_v)+"', '"+ str(PartB_Prac_Int_Marks2_v)+"','"+ str(PartB_Total_Marks2_v) +"',  \
                '"+ PartB_SUB3_v +"', '"+ str(PartB_TH_Marks3_v)+"', '"+ str(PartB_Prac_Int_Marks3_v)+"','"+ str(PartB_Total_Marks3_v) +"', \
                '"+ PartB_SUB4_v +"', '"+ str(PartB_TH_Marks4_v)+"', '"+ str(PartB_Prac_Int_Marks4_v)+"','"+ str(PartB_Total_Marks4_v) +"', \
                '"+ str(PartB_Total_v) +"', '"+ str(Total_Max_Marks_v)+"', '"+ str(Total_Obt_Marks_v)+"','"+ str(Final_Result_v) +"' , SYSDATE)"               
        cur.execute(insert_res) # Execute an INSERT statement
        conn.commit()
        
        update_IpStatus = "UPDATE I_PUC_RES_25 SET PROCESS_STATUS = 'DONE', PROCESS_USER = '"+ str(v_process_user) +"' WHERE HTNO = '"+ str(v_HTNO) +"'"
        cur.execute(update_IpStatus)
        conn.commit() 
    except:
        update_IpStatus = "UPDATE I_PUC_RES_25 SET PROCESS_STATUS = 'NA', PROCESS_USER = '"+ str(v_process_user) +"' WHERE HTNO = '"+ str(v_HTNO) +"'"
        cur.execute(update_IpStatus)
        conn.commit()
driver.quit()
    



       
                        
