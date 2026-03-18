import sqlite3
from werkzeug.security import generate_password_hash
# This defines which functions are available for import when using 'from db.db import *'
__all__ = [
    "get_all_films",
    "get_film_by_id",
    "create_film",
    "update_film",
    "delete_film",
    "create_user",
    "validate_login",
    "get_user_by_username",
    "get_user_by_id",
]

# Establish connection to the SQLite database

from test_data import films_data # Import the test data
# This script should be run once to set up the database schema and initial data

# Database will be created in the same directory as this script and named 'database.db'
connection = sqlite3.connect('database.db')

# This opens the schema.sql file and executes its contents to create the necessary tables
with open('schema.sql') as f:
    connection.executescript(f.read())

# Create a cursor object to execute SQL commands
cur = connection.cursor()

# Insert initial data into the user table
cur.execute("INSERT INTO users (username, password) VALUES (?, ?)",
            ('admin', generate_password_hash('password'))
            )

cur.execute("INSERT INTO users (username, password) VALUES (?, ?)",
            ('user1', generate_password_hash('password'))
            )

# Create films based on films_data in test_data.py
for film in films_data:
    cur.execute("INSERT INTO films (user, title, tagline, director, poster, release_year, genre, watched, rating, review) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (2, film['title'], film['tagline'], film['director'], film['poster'], film['release_year'], film['genre'], film['watched'], film['rating'], film['review'])
                )

# Commit the changes to the database and close the connection
connection.commit()
connection.close()
