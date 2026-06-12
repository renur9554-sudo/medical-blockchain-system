from flask import Flask, render_template, request, redirect, session
import os
from config import *
from utils.hash_utils import generate_hash
from blockchain.blockchain import init_blockchain, add_block, verify_block, load_chain

app = Flask(__name__)
app.secret_key = SECRET_KEY

# Setup folders
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs('data', exist_ok=True)

# Initialize blockchain file
init_blockchain()

# ---------- ROUTES ---------- #

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')

    # ✅ Check against USERS dict
    if username in USERS and USERS[username] == password:
        session['user'] = username
        return redirect('/dashboard')
    else:
        return render_template('login.html', error="Invalid Login ❌")

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect('/')
    # Load chain for dashboard records
    data = load_chain()
    return render_template('dashboard.html', user=session['user'], data=data)

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if 'user' not in session:
        return redirect('/')
    if request.method == 'POST':
        file = request.files['file']
        if file.filename == "":
            return "No file selected ❌"

        path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(path)

        file_hash = generate_hash(path)
        add_block(file.filename, file_hash)   # ✅ Store in blockchain

        return render_template('result.html',
                               result="Stored ✔",
                               hash=file_hash,
                               file=file.filename)
    return render_template('upload.html')

@app.route('/verify', methods=['GET', 'POST'])
def verify():
    if 'user' not in session:
        return redirect('/')
    if request.method == 'POST':
        file = request.files['file']
        if file.filename == "":
            return "No file selected ❌"

        path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(path)

        file_hash = generate_hash(path)
        if verify_block(file_hash):
            result = "Verified ✔"
        else:
            result = "Not Found in Blockchain ❌"   # ✅ clearer message

        return render_template('result.html',
                               result=result,
                               hash=file_hash,
                               file=file.filename)
    return render_template('verify.html')

@app.route('/records')
def records():
    if 'user' not in session:
        return redirect('/')
    data = load_chain()
    return render_template('records.html', data=data)

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
