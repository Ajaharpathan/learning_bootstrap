import os
from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

def get_db_connection():
    config = {
        "host": os.environ.get("DB_HOST", "localhost"),
        "user": os.environ.get("DB_USER", "root"),
        "password": os.environ.get("DB_PASSWORD", ""),
        "database": os.environ.get("DB_NAME", "pathan_construction"),
        "port": int(os.environ.get("DB_PORT", 3306)),
        "use_pure": True,
    }
    ssl_ca = os.environ.get("DB_SSL_CA")
    if ssl_ca:
        config["ssl_ca"] = ssl_ca
        config["ssl_verify_cert"] = True
    return mysql.connector.connect(**config)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/services')
def services():
    return render_template('Services.html')

@app.route('/gallery')
def gallery():
    return render_template('gallary.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/submit-contact', methods=['POST'])
def submit_contact():
    name = request.form['name']
    email = request.form['email']
    time_limit = request.form['time_limit']
    message = request.form['message']

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO contacts (name, email, time_limit, message) VALUES (%s, %s, %s, %s)",
        (name, email, time_limit, message)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return "Thank you! Your contact inquiry has been saved. <a href='/contact'>Go Back</a>"

@app.route('/submit-feedback', methods=['POST'])
def submit_feedback():
    name = request.form['name']
    email = request.form['email']
    rating = request.form['rating']
    feedback = request.form['feedback']

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO feedbacks (name, email, rating, feedback) VALUES (%s, %s, %s, %s)",
        (name, email, rating, feedback)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return "Thank you for your feedback! <a href='/contact'>Go Back</a>"

if __name__ == '__main__':
    app.run(debug=True)