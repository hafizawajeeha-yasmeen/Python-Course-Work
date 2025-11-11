import pyodbc 
conn = pyodbc.connect('Driver={SQL Server};'
                      'Server=COREI5\SQLEXPRESS;'
                      'Database=Wajeeha;'
                      'Trusted_Connection=yes;')
 
cursor = conn.cursor()
cursor.execute('SELECT * FROM Wajeeha.dbo.Names1')
 
for row in cursor:
    print(row)