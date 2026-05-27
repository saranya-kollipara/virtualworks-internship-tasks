from flask import Flask, request, jsonify, render_template
import sqlite3

app = Flask(__name__)

# Initialize the database table
def init_db():
    with sqlite3.connect('database.db') as conn:
        conn.execute('CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, content TEXT)')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/notes', methods=['GET', 'POST'])
def handle_notes():
    with sqlite3.connect('database.db') as conn:
        if request.method == 'POST':
            # Save a new note sent from the frontend
            content = request.json.get('content')
            conn.execute('INSERT INTO notes (content) VALUES (?)', (content,))
            return jsonify({'status': 'success'}), 201
        
        # Retrieve all notes to display on the page
        cursor = conn.execute('SELECT content FROM notes')
        notes = [{'content': row[0]} for row in cursor.fetchall()]
        return jsonify(notes)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
