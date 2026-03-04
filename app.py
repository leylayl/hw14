from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# This key is required to encrypt the "wristband" (the session cookie)
app.secret_key = 'purple_secret_key_123'

# Mock Databases (In a real app, these would be SQL tables)
users = {}   # Format: { "username": "hashed_password" }
todos = {}   # Format: { "username": ["Task 1", "Task 2"] }

@app.route('/')
def index():
    # If the user isn't logged in, send them to the login page
    if 'user' not in session:
        return redirect(url_for('login'))
    
    # Fetch tasks for the current logged-in user
    user_tasks = todos.get(session['user'], [])
    return render_template('index.html', tasks=user_tasks)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username in users:
            flash("That username is taken!")
            return redirect(url_for('register'))
        
        # Hashing the password - NEVER store plain text!
        users[username] = generate_password_hash(password)
        flash("Registration successful! Please log in.")
        return redirect(url_for('login'))
        
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        hashed_pw = users.get(username)
        
        # check_password_hash compares the input to the secure hash
        if hashed_pw and check_password_hash(hashed_pw, password):
            session['user'] = username
            return redirect(url_for('index'))
        
        flash("Invalid username or password.")
        
    return render_template('login.html')

@app.route('/add', methods=['POST'])
def add_task():
    if 'user' in session:
        task = request.form.get('task')
        username = session['user']
        
        if username not in todos:
            todos[username] = []
            
        todos[username].append(task)
        
    return redirect(url_for('index'))

@app.route('/logout')
def logout():
    # Remove the user from the session "wristband"
    session.pop('user', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    # Setting debug=True lets you see errors and auto-restarts the server
    app.run(debug=True)
    