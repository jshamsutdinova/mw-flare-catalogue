import sqlite3
import csv

conn = sqlite3.connect('db.sqlite3')
cursor = conn.cursor()

query = "SELECT * FROM catalogue_flare"
cursor.execute(query)

data = cursor.fetchall()

with open('output.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow([i[0] for i in cursor.description])
    writer.writerows(data)

conn.close()
