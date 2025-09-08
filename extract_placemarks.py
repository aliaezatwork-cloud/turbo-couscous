import sqlite3
import csv
import os

# --- EDIT THESE LISTS TO CUSTOMIZE YOUR MAP ---

# Add the names of important cities you want to appear in RED.
# (Use the exact names as they appear in your database)
IMPORTANT_CITIES = [
    "الرياض",
    "Riyadh",
    "مكة المكرمة",
    "Mecca",
    "المدينة المنورة",
    "Medina",
    "جدة",
    "Jeddah",
    "الدمام",
    "Dammam"
]

# Add keywords that identify a place as a DESERT.
# If a placemark's name contains any of these words, it will be styled in BOLD BLACK.
DESERT_KEYWORDS = [
    "صحراء",  # Desert
    "نفود",   # Nafud (sand desert)
    "الربع الخالي" # The Empty Quarter
]

# ---------------------------------------------

# Define the path to the database and the output CSV file
db_file = os.path.join('android', 'app', 'src', 'main', 'res', 'raw', 'saudia2.db')
csv_file = 'placemarks.csv'

print(f"Reading from database: {db_file}")
print(f"Writing to CSV: {csv_file}")

try:
    # Connect to the SQLite database
    con = sqlite3.connect(db_file)
    con.row_factory = sqlite3.Row # Allows accessing columns by name
    cur = con.cursor()

    # Query the placemarks table
    cur.execute("SELECT name, longitude, latitude FROM placemarks")
    rows = cur.fetchall()

    # Write the data to a CSV file
    with open(csv_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        # Write header
        writer.writerow(['name', 'lon', 'lat', 'feature_type'])
        
        # Write data rows
        for row in rows:
            name = row['name']
            feature_type = 'default_placemark' # Default type

            if name in IMPORTANT_CITIES:
                feature_type = 'important_city'
            else:
                for keyword in DESERT_KEYWORDS:
                    if keyword in name:
                        feature_type = 'desert'
                        break # Found a keyword, no need to check others
            
            writer.writerow([name, row['longitude'], row['latitude'], feature_type])

    con.close()
    print(f"Successfully exported {len(rows)} placemarks to {csv_file} with custom feature types.")

except sqlite3.Error as e:
    print(f"Database error: {e}")
except Exception as e:
    print(f"An error occurred: {e}") 