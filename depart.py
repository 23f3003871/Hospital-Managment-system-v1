import sqlite3
from models import Department

# Connect to the database
conn = sqlite3.connect("hospital.db")
cursor = conn.cursor()

# Insert multiple departments
departments = [
    ("Cardiology", "Heart and blood vessel treatments", 5),
    ("Oncology", "Cancer diagnosis and treatment", 3),
    ("Pediatrics", "Child health and care", 4),
    ("Neurology", "Brain and nervous system department", 2)
]

cursor.executemany(
    "INSERT INTO departments (name, description, doctors_registered) VALUES (?, ?, ?)",
    departments
)

# Commit and close
conn.commit()

conn.close()

print("Departments added successfully!")


