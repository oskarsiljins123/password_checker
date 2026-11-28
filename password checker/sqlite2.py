import sqlite3

connection = sqlite3.connect("querry.db")
querry_cursor = connection.cursor()

user_imp = input("Enter a username to check: ")

querry = """ CREATE TABLE IF NOT EXISTS
querry_tb(querry_col text)"""

querry_cursor.execute(querry)

querry_cursor.execute('''INSERT INTO querry_tb (querry_col) VALUES ('bob'), ('alice'), ('charlie'), ('david'), ('eve'), ('frank'), ('grace'), ('heidi'), ('ivan'), ('judy')''')

querry_cursor.execute('''select * from querry_tb where querry_col = ?''', (user_imp,))
if querry_cursor.fetchone():
    print("Username exists in the database.")
else:
    print("Username does not exist in the database.")