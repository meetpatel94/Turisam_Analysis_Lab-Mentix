import mysql.connector
import pandas as pd

# -------------------------------
# MySQL Connection
# -------------------------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",  
    database="tourism_db"
)

# -------------------------------
# Fetch data from final_merged_data
# -------------------------------
query = "SELECT * FROM final_merged_data LIMIT 10;"
df = pd.read_sql(query, conn)

print("Data from final_merged_data:")
print(df)

# -------------------------------
# Close connection
# -------------------------------
conn.close()
