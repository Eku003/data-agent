

import sqlite3


def get_schema():

    conn = sqlite3.connect("air_quality.db")

    cursor = conn.cursor()

    cursor.execute("PRAGMA table_info(city_day)")

    columns = cursor.fetchall()

    conn.close()

    return columns


def run_sql(query):

    conn = None

    try:

        # Safeguard 1: Read-only connection
        conn = sqlite3.connect(
            "file:air_quality.db?mode=ro",
            uri=True
        )

        cursor = conn.cursor()

        # Safeguard 2: Basic query validation
        cleaned_query = query.strip()

        if not cleaned_query.upper().startswith(("SELECT", "WITH")):
            return "Error: Only SELECT and WITH queries are allowed."

        # Reject multiple SQL statements
        if ";" in cleaned_query.rstrip(";"):
            return "Error: Multiple SQL statements are not allowed."

        # Execute query
        cursor.execute(cleaned_query)

        # Safeguard 3: Return at most 50 rows
        rows = cursor.fetchmany(50)

        return rows

    except sqlite3.Error as e:

        return f"SQL Error: {e}"

    finally:

        if conn is not None:
            conn.close()


if __name__ == "__main__":

    print("DATABASE SCHEMA:")
    print(get_schema())

    print("\nSQL QUERY:")
    print(run_sql(
        "SELECT City, AVG(AQI) FROM city_day GROUP BY City LIMIT 5"
    ))

