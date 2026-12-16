import sqlite3

DATABASE_NAME = "job_tracker.db"

def get_db_connection():
    conn = sqlite3.connect(DATABASE_NAME, timeout= 10)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():

    conn = get_db_connection()
    
    try:
        
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS application(
                id INTEGER PRIMARY KEY AUTOINCREMENT, 
                company TEXT NOT NULL, 
                job_title TEXT NOT NULL, 
                location TEXT, 
                status TEXT, 
                applied_date TEXT
            )
        """)
        
        columns = [
            column[1]
            for column in cursor.execute(
                "PRAGMA table_info(application)"
            ).fetchall()
        ]
        
        if "application_source" not in columns:
            cursor.execute(
                "ALTER TABLE application ADD COLUMN application_source TEXT"
            )

        conn.commit()
        
    finally:
        
        conn.close()