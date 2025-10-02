# ==============================================================
# Sample Data Sources for Telecom Leakage System
# Formats handled: CSV, JSON, PostgreSQL, XML, Log
# All generated files will be saved in a "data" folder
# ==============================================================

import os
import json
import csv
import psycopg2
from xml.etree.ElementTree import Element, SubElement, tostring

# =======================
# Create data folder
# =======================
os.makedirs("data", exist_ok=True)


# =======================
# 1. CDR files (CSV)
# =======================
cdr_data = [
    {"call_id": "C123", "msisdn": "971501234567", "duration_sec": 120, "charge": 1.5},
    {"call_id": "C124", "msisdn": "971507654321", "duration_sec": 300, "charge": 3.0},
    {"call_id": "C125", "msisdn": "971509876543", "duration_sec": 60,  "charge": 0.75},
    {"call_id": "C126", "msisdn": "971502223344", "duration_sec": 450, "charge": 4.25},
    {"call_id": "C127", "msisdn": "971504445566", "duration_sec": 200, "charge": 2.1},
]

with open("data/cdr_sample.csv", "w", newline="") as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=cdr_data[0].keys())
    writer.writeheader()
    writer.writerows(cdr_data)


# =======================
# 2. Billing systems (JSON)
# =======================
billing_data = [
    {"invoice_id": "INV20250929001", "customer_id": "CUST1001", "amount": 250.75, "status": "PAID", "date": "2025-09-29"},
    {"invoice_id": "INV20250929002", "customer_id": "CUST1002", "amount": 150.00, "status": "UNPAID", "date": "2025-09-28"},
    {"invoice_id": "INV20250929003", "customer_id": "CUST1003", "amount": 99.99,  "status": "PAID", "date": "2025-09-27"},
    {"invoice_id": "INV20250929004", "customer_id": "CUST1004", "amount": 375.40, "status": "PENDING", "date": "2025-09-29"},
    {"invoice_id": "INV20250929005", "customer_id": "CUST1005", "amount": 500.00, "status": "PAID", "date": "2025-09-26"},
]

with open("data/billing_sample.json", "w") as jsonfile:
    json.dump(billing_data, jsonfile, indent=4)


# =======================
# 3. Customer databases (PostgreSQL)
# =======================
print("Connecting to PostgreSQL database...")

try:
    conn = psycopg2.connect(
        host="localhost",
        database="customer_db",
        user="postgres",
        password="postgres",
        port="5000"
    )
    cursor = conn.cursor()

    # Recreate customers table
    cursor.execute("DROP TABLE IF EXISTS customers")
    cursor.execute("""
        CREATE TABLE customers (
            customer_id TEXT PRIMARY KEY,
            name TEXT,
            msisdn TEXT,
            plan TEXT
        )
    """)

    customers = [
        ("CUST1001", "Ali Ahmed", "971501234567", "Prepaid"),
        ("CUST1002", "Sara Khan", "971507654321", "Postpaid"),
        ("CUST1003", "Mohammed Ali", "971509876543", "Prepaid"),
        ("CUST1004", "Fatima Noor", "971502223344", "Postpaid"),
        ("CUST1005", "Omar Hassan", "971504445566", "Hybrid"),
    ]

    cursor.executemany("INSERT INTO customers VALUES (%s, %s, %s, %s)", customers)
    conn.commit()
    print("✅ Customers table created and populated.")

except psycopg2.Error as e:
    print("❌ Error while connecting to Postgres:", e)

finally:
    if conn:
        conn.close()


# =======================
# 4. Rating engines (XML)
# =======================
root = Element("rating")

records = [
    {"event_id": "E12345", "rate_plan": "Standard", "charge": "1.50"},
    {"event_id": "E12346", "rate_plan": "Premium", "charge": "3.00"},
    {"event_id": "E12347", "rate_plan": "Economy", "charge": "0.90"},
    {"event_id": "E12348", "rate_plan": "Standard", "charge": "2.20"},
    {"event_id": "E12349", "rate_plan": "Premium", "charge": "5.50"},
]

for rec in records:
    record = SubElement(root, "record")
    SubElement(record, "event_id").text = rec["event_id"]
    SubElement(record, "rate_plan").text = rec["rate_plan"]
    SubElement(record, "charge").text = rec["charge"]

with open("data/rating_sample.xml", "wb") as xmlfile:
    xmlfile.write(tostring(root))


# =======================
# 5. Mediation systems (Log)
# =======================
mediation_logs = """2025-09-29 10:00:01 | EventID=E12345 | Status=Processed
2025-09-29 10:05:12 | EventID=E12346 | Status=Failed
2025-09-29 10:10:30 | EventID=E12347 | Status=Processed
2025-09-29 10:15:45 | EventID=E12348 | Status=Processed
2025-09-29 10:20:59 | EventID=E12349 | Status=Failed
"""

with open("data/mediation_sample.log", "w") as logfile:
    logfile.write(mediation_logs)

print("✅ Data generation complete: CSV, JSON, PostgreSQL, XML, Log files created.")
