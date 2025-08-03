from flask import Flask
import mysql.connector
import os

app = Flask(__name__)

@app.route('/')
def hello():
    return "Updated version from Docker!"

@app.route('/db-test')
def db_test():
    try:
        # Read DB credentials from environment variables
        conn = mysql.connector.connect(
            host=os.getenv('DB_HOST', 'db'),
            user=os.getenv('DB_USER', 'root'),
            password=os.getenv('DB_PASSWORD', 'example'),
            database=os.getenv('DB_NAME', 'mydatabase')
        )
        cursor = conn.cursor()
        cursor.execute("SELECT DATABASE();")
        db_name = cursor.fetchone()[0]
        cursor.close()
        conn.close()
        return f"✅ Successfully connected to the database: {db_name}"
    except Exception as e:
        return f"❌ Database connection failed: {str(e)}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)

