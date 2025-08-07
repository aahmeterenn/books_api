from flask import Flask, request,jsonify,render_template,request
import json
import pymysql
import requests
app = Flask(__name__)

def db_connection():
    conn = None
    try:
        conn = pymysql.connect(host = 'sql7.freesqldatabase.com',
                               database = 'sql7793879',
                                user = 'sql7793879',
                                password='vMlrMMqeEN',
                                charset='utf8mb4',
                                cursorclass= pymysql.cursors.DictCursor,
                                port = 3306)
    except pymysql.Error as e:
        print(e)
    return conn
@app.route('/', methods=['GET', 'POST'])
def index():
    books = []
    query = ""
    if request.method == 'POST':
        query = request.form.get('query')
        if query:
            url = f"https://openlibrary.org/search.json?q={query}"
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
                docs = data.get("docs", [])[:10]  # ilk 10 sonucu al
                for doc in docs:
                    books.append({
                        "title": doc.get("title", "Başlık yok"),
                        "author": ", ".join(doc.get("author_name", ["Bilinmiyor"])),
                        "year": doc.get("first_publish_year", "Tarih yok"),
                        "cover_id": doc.get("cover_i", None),
                    })
    return render_template('index.html', books=books, query=query)

@app.route('/books',methods=['GET','POST'])
def books():
    conn = db_connection()
    cursor = conn.cursor()
    if request.method == 'GET':
        cursor.execute("SELECT * FROM book")
        books = [
            dict(id=row['id'], author = row['author'], language=row['language'], title=row['title'])
            for row in cursor.fetchall()
        ]
        
        return jsonify(books)
    if request.method == 'POST':
        new_author = request.form['author']
        new_lang= request.form['language']
        new_title = request.form['title']
        sql = """INSERT INTO book (author,language,title) VALUES (%s,%s,%s)"""

        cursor.execute(sql,(new_author,new_lang,new_title))
        conn.commit()
        return f"Book with the id: {cursor.lastrowid} created successfully",201
    
@app.route('/book/<int:id>', methods=['GET','PUT','DELETE'])
def single_book(id):
    conn = db_connection()
    cursor = conn.cursor()
    book = None
    if request.method == 'GET':
        cursor.execute("SELECT * FROM book WHERE id=%s", (id,))
        rows = cursor.fetchall()
        for r in rows:
            book = r
        if book is not None:
            return jsonify(book), 200
        else:
            return "Something Wrong",404
    if request.method == 'PUT':
        sql = """UPDATE book
                SET title=%s,
                    author=%s,
                    language=%s
                WHERE id=%s"""
      
        author = request.form['author']
        language = request.form['language']
        title = request.form['title']
        updated_book = {
                    'id':id,
                    'author': author,
                    'language': language,
                    'title': title
            }
        cursor.execute(sql, (author, language, title, id))
        conn.commit()
        return jsonify(updated_book)
    if request.method == 'DELETE':
       sql = """DELETE FROM book WHERE id=%s"""
       cursor.execute(sql,(id,))
       conn.commit()
       return "The book with id: {} has been deleted.".format(id), 200
    
if __name__ == '__main__':
    app.run(debug=True)