import sqlite3
from pathlib import Path

DB_PATH = Path("data/seen_articles.db")


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def initialize_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS seen_articles (
                url TEXT PRIMARY KEY,
                title TEXT,
                processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def article_exists(url):
    with get_connection() as connection:
        result = connection.execute(
            "SELECT 1 FROM seen_articles WHERE url = ?",
            (url,)
        ).fetchone()

    return result is not None


def save_article(article):
    with get_connection() as connection:
        connection.execute(
            """
            INSERT OR IGNORE INTO seen_articles (url, title)
            VALUES (?, ?)
            """,
            (article["link"], article["title"])
        )