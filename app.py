from flask import Flask, render_template, request, jsonify, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('faqs.db')
    conn.row_factory = sqlite3.Row
    return conn

# --- USER ROUTES ---

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['GET'])
def search():
    keyword = request.args.get('q', '')
    conn = get_db_connection()
    # Search in Question, Answer, and Category
    query = "SELECT * FROM faqs WHERE question LIKE ? OR answer LIKE ? OR category LIKE ?"
    search_term = f'%{keyword}%'
    results = conn.execute(query, (search_term, search_term, search_term)).fetchall()
    conn.close()
    
    faq_list = [dict(row) for row in results]
    return jsonify(faq_list)

# --- ADMIN ROUTES ---

@app.route('/admin')
def admin():
    conn = get_db_connection()
    faqs = conn.execute('SELECT * FROM faqs').fetchall()
    conn.close()
    return render_template('admin.html', faqs=faqs)

@app.route('/admin/add', methods=['POST'])
def add_faq():
    question = request.form['question']
    answer = request.form['answer']
    category = request.form['category']
    
    conn = get_db_connection()
    conn.execute('INSERT INTO faqs (question, answer, category) VALUES (?, ?, ?)', 
                 (question, answer, category))
    conn.commit()
    conn.close()
    return redirect(url_for('admin'))

@app.route('/admin/delete/<int:id>')
def delete_faq(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM faqs WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('admin'))

if __name__ == '__main__':
    app.run(debug=True)