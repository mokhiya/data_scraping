import sqlite3

DB_NAME = "hockey_team.db"  


# creates connection with DB
def get_connection():
    return sqlite3.connect(DB_NAME)

# creates table
def create_table():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS teams (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            team TEXT,
            year INTEGER,
            wins INTEGER,
            losses INTEGER,
            ot_losses INTEGER,
            win_pct REAL,
            goals_for INTEGER,
            goals_against INTEGER,
            diff INTEGER
        )
    """)
    conn.commit()
    conn.close()


# inserts data to table
def insert_team(data: dict):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO teams (
            team, year, wins, losses, ot_losses,
            win_pct, goals_for, goals_against, diff
        ) VALUES (
            :team, :year, :wins, :losses, :ot_losses,
            :win_pct, :goals_for, :goals_against, :diff
        )
    """, data)
    conn.commit()
    conn.close()


# selecting all data from DB
def select_all():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM teams")
    rows = cur.fetchall()
    conn.close()
    return rows
