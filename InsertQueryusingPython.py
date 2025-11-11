import pyodbc 
conn = pyodbc.connect('Driver={SQL Server};'
                      'Server=COREI5\SQLEXPRESS;'
                      'Database=Wajeeha;'
                      'Trusted_Connection=yes;')
from datetime import datetime

# datetime object containing current date and time
now = datetime.now()
 
print("now =", now)

# dd/mm/YY H:M:S
dt_string = now.strftime("%d/%m/%Y %H:%M:%S")
print("date and time =", dt_string)


 
cursor = conn.cursor()

cursor.execute('''INSERT INTO Wajeeha.dbo.myData(id,name,date) 
VALUES (4,'Amna',?)


''',(dt_string))
               
conn.commit()
print ("Data sent successfully.")


 



