from utils.db_helper import OracleDB
from datetime import datetime

# Read SQL file
with open("queries/employee_query.sql", "r") as file:
    query = file.read()

# Execute query
db = OracleDB()

df = db.execute_query(query)

# Dynamic output file name
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

output_file = f"output/employees_{timestamp}.csv"

# Save CSV
df.to_csv(output_file, index=False)

print("Data extracted successfully!")

print(f"Output File: {output_file}")

print(df.head())