import sqlite3
from datetime import datetime

# -------------------------------
# 🔹 Database Path
# -------------------------------
DB_PATH = "database/db.sqlite3"

# -------------------------------
# 🔹 Create Table (if not exists)
# -------------------------------
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            prediction TEXT,
            class INTEGER,
            confidence REAL,
            timestamp TEXT
        )
    """)

    conn.commit()
    conn.close()


# Initialize DB when file loads
init_db()


# -------------------------------
# 🔹 Save Prediction Result
# -------------------------------
def save_result(result):
    """
    result = {
        "prediction": "Healthy",
        "class": 0,
        "confidence": 0.92
    }
    """
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO predictions (prediction, class, confidence, timestamp)
            VALUES (?, ?, ?, ?)
        """, (
            result.get("prediction"),
            result.get("class"),
            result.get("confidence"),
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        conn.commit()
        conn.close()

    except Exception as e:
        print("DB Save Error:", str(e))


# -------------------------------
# 🔹 Get History
# -------------------------------
def get_history():
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, prediction, class, confidence, timestamp
            FROM predictions
            ORDER BY id DESC
        """)

        rows = cursor.fetchall()
        conn.close()

        # Convert to JSON format
        history = []
        for row in rows:
            history.append({
                "id": row[0],
                "prediction": row[1],
                "class": row[2],
                "confidence": row[3],
                "timestamp": row[4]
            })

        return history

    except Exception as e:
        print("DB Fetch Error:", str(e))
        return []