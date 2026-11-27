
import sqlite3
from pathlib import Path
from models import CellData, Geolocation


DB_NAME = Path(__file__).resolve().parent / "netmonitor.db"


def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS cells (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                radio_type TEXT NOT NULL,
                mcc INTEGER NOT NULL,
                mnc INTEGER NOT NULL,
                lac INTEGER NOT NULL,
                cid INTEGER NOT NULL,
                latitude REAL NOT NULL,
                longitude REAL NOT NULL,
                accuracy INTEGER NOT NULL,
                timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(radio_type, mcc, mnc, lac, cid)
            )
        """)


def save_cell(cell: CellData, location: Geolocation):
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            INSERT INTO cells (
                radio_type, mcc, mnc, lac, cid,
                latitude, longitude, accuracy
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(radio_type, mcc, mnc, lac, cid)
            DO UPDATE SET
                latitude = excluded.latitude,
                longitude = excluded.longitude,
                accuracy = excluded.accuracy,
                timestamp = CURRENT_TIMESTAMP
        """, (
            cell.radio_type,
            cell.mcc,
            cell.mnc,
            cell.lac,
            cell.cid,
            location.latitude,
            location.longitude,
            location.accuracy
        ))


def get_history():
    with sqlite3.connect(DB_NAME) as conn:
        return conn.execute("""
            SELECT * FROM cells
            ORDER BY timestamp DESC
        """).fetchall()
