import sqlite3
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'health.db')

def get_db_connection():
    """Create database connection."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize database with tables."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Medications table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS medications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            dosage TEXT NOT NULL,
            time_scheduled TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            is_active INTEGER DEFAULT 1
        )
    ''')
    
    # Health logs table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS health_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_note TEXT,
            symptom TEXT,
            logged_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Medication reminders table (tracks when reminders were given)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reminders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            medication_id INTEGER NOT NULL,
            reminder_time TEXT NOT NULL,
            reminded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (medication_id) REFERENCES medications(id)
        )
    ''')
    
    conn.commit()
    conn.close()

def add_medication(name, dosage, time_scheduled):
    """Add a new medication."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO medications (name, dosage, time_scheduled)
        VALUES (?, ?, ?)
    ''', (name, dosage, time_scheduled))
    conn.commit()
    conn.close()

def get_medications():
    """Get all active medications."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM medications WHERE is_active = 1 ORDER BY time_scheduled')
    medications = cursor.fetchall()
    conn.close()
    return medications

def delete_medication(med_id):
    """Soft delete a medication."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('UPDATE medications SET is_active = 0 WHERE id = ?', (med_id,))
    conn.commit()
    conn.close()

def log_health_note(user_note, symptom=""):
    """Log a health note."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO health_logs (user_note, symptom)
        VALUES (?, ?)
    ''', (user_note, symptom))
    conn.commit()
    conn.close()

def get_health_logs():
    """Get recent health logs."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM health_logs ORDER BY logged_at DESC LIMIT 20')
    logs = cursor.fetchall()
    conn.close()
    return logs

def record_reminder(medication_id):
    """Record that a reminder was shown."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO reminders (medication_id, reminder_time)
        VALUES (?, ?)
    ''', (medication_id, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()

def get_medication_by_id(med_id):
    """Get a specific medication by ID."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM medications WHERE id = ?', (med_id,))
    medication = cursor.fetchone()
    conn.close()
    return medication

# Initialize database on module load
if not os.path.exists(DB_PATH):
    init_db()
