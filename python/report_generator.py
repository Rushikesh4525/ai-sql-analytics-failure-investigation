
import pandas as pd
import os
import re

from python.db_connection import create_connection


# Get the project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# SQL file location
SQL_FILE = os.path.join(BASE_DIR, "sql", "business_reports.sql")

# Reports output folder
REPORTS_FOLDER = os.path.join(BASE_DIR, "reports")


def generate_reports():

    # Create reports folder if it does not exist
    os.makedirs(REPORTS_FOLDER, exist_ok=True)

    # Read all SQL queries
    with open(SQL_FILE, "r", encoding="utf-8") as file:
        sql_content = file.read()

    # Separate queries using their question headings
    query_blocks = re.split(r"(?=-- Q\d+\.)", sql_content)

    # Connect to MySQL
    connection = create_connection()
    cursor = connection.cursor()

    try:

        report_count = 0

        for block in query_blocks:

            lines = block.strip().splitlines()

            if not lines or not lines[0].startswith("-- Q"):
                continue

            # Extract report name
            report_name = lines[0].replace("--", "").strip()

            # Extract SQL query
            query = "\n".join(
                line for line in lines[1:]
                if not line.strip().startswith("--")
            ).strip()

            if not query:
                continue

            query = query.rstrip(";")

            # Execute SQL query
            cursor.execute(query)

            # Fetch results
            results = cursor.fetchall()

            # Get column names
            columns = [column[0] for column in cursor.description]

            # Convert results into DataFrame
            dataframe = pd.DataFrame(results, columns=columns)

            # Create safe filename
            filename = re.sub(r"[^a-zA-Z0-9]+", "_", report_name)
            filepath = os.path.join(REPORTS_FOLDER, filename + ".csv")

            # Export to CSV
            dataframe.to_csv(filepath, index=False)

            report_count += 1

            print(f"Generated: {report_name}")

        print("\nTotal reports generated:", report_count)

    finally:

        cursor.close()
        connection.close()


if __name__ == "__main__":
    generate_reports()
