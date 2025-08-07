import pymysql

conn = pymysql.connect(
    host='sql7.freesqldatabase.com',
    database='sql7793879',
    user='sql7793879',
    password='vMlrMMqeEN',
    charset='utf8mb4',
    cursorclass=pymysql.cursors.DictCursor,
    port=3306
)

cursor = conn.cursor()

# Önce tabloyu sil
cursor.execute("DROP TABLE IF EXISTS book")

# Ardından tabloyu AUTO_INCREMENT ile oluştur
sql_query = """
CREATE TABLE book(
    id INT PRIMARY KEY AUTO_INCREMENT,
    author VARCHAR(255) NOT NULL,
    language VARCHAR(100) NOT NULL,
    title VARCHAR(255) NOT NULL
)
"""
cursor.execute(sql_query)
conn.commit()
conn.close()