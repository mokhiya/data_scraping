from db import select_all

# Fetches all records from the database
rows = select_all()

print("Total records in the DB:", len(rows))
print("First 5 records:")

for row in rows[:5]:
    print(row)
