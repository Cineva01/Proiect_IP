import mysql.connector

parola = open('parola database.txt').read().strip()

con = mysql.connector.connect(
    host='gateway01.eu-central-1.prod.aws.tidbcloud.com',
    port=4000,
    user='3JmsDjvdPa6Q8GK.root',
    password=parola,
    database='encrypted_folder',
    ssl_ca='isrgrootx1.pem',
    ssl_verify_identity=True
)

cursor = con.cursor()
cursor.execute('Select Count(*) From users')
print('Conectat! Utilizatori in baza de date : ', cursor.fetchall()[0])
con.close()
