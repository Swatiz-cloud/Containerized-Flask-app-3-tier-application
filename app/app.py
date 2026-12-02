
from flask import Flask
import mysql.connector
import os

app = Flask(__name__)

@app.route("/")
def home():
    try:
        conn = mysql.connector.connect(
            host=os.environ["DB_HOST"],
            user=os.environ["DB_USER"],
            password=os.environ["DB_PASSWORD"],
            database=os.environ["DB_NAME"]
        )

        cursor = conn.cursor()
        cursor.execute("SELECT VERSION()")
        version = cursor.fetchone()[0]

        cursor.close()
        conn.close()

        return f"""
        <h1>3-Tier Docker Architecture</h1>
        <h2>Web Tier: Nginx</h2>
        <h2>Application Tier: Flask</h2>
        <h2>Database Tier: MySQL</h2>
        <p>Database Connected Successfully!</p>
        <p>MySQL Version: {version}</p>
        """

    except Exception as e:
        return f"Database connection error: {e}", 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
