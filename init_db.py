import sqlite3

connection = sqlite3.connect("tracker.db")

with open("schema.sql") as file:
    connection.executescript(file.read())

connection.close()