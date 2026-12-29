
from python.db_connection import create_connection


def run_data_quality_checks():

    connection = create_connection()
    cursor = connection.cursor()

    try:

        # Six data quality checks
        checks = [

            {
                "name": "Missing Customer Emails",
                "table": "customers",
                "query": """
                    SELECT COUNT(*)
                    FROM customers
                    WHERE email IS NULL OR TRIM(email) = ''
                """
            },

            {
                "name": "Missing Customer Cities",
                "table": "customers",
                "query": """
                    SELECT COUNT(*)
                    FROM customers
                    WHERE city IS NULL OR TRIM(city) = ''
                """
            },

            {
                "name": "Missing Customer States",
                "table": "customers",
                "query": """
                    SELECT COUNT(*)
                    FROM customers
                    WHERE state IS NULL OR TRIM(state) = ''
                """
            },

            {
                "name": "Orders Without Order Items",
                "table": "orders",
                "query": """
                    SELECT COUNT(*)
                    FROM orders
                    LEFT JOIN order_items
                        ON orders.order_id = order_items.order_id
                    WHERE order_items.order_item_id IS NULL
                """
            },

            {
                "name": "Orders Without Payment Records",
                "table": "orders",
                "query": """
                    SELECT COUNT(*)
                    FROM orders
                    LEFT JOIN payments
                        ON orders.order_id = payments.order_id
                    WHERE payments.payment_id IS NULL
                """
            },

            {
                "name": "Order Total Mismatch",
                "table": "orders",
                "query": """
                    SELECT COUNT(*)
                    FROM orders
                    INNER JOIN (
                        SELECT
                            order_id,
                            SUM(quantity * unit_price) AS item_total
                        FROM order_items
                        GROUP BY order_id
                    ) AS order_totals
                        ON orders.order_id = order_totals.order_id
                    WHERE orders.total_amount != order_totals.item_total
                """
            }

        ]

        for check in checks:

            # Count records checked
            cursor.execute(
                f"SELECT COUNT(*) FROM {check['table']}"
            )

            records_checked = cursor.fetchone()[0]

            # Execute data quality query
            cursor.execute(check["query"])

            failed_records = cursor.fetchone()[0]

            # Determine status
            if failed_records == 0:
                dq_status = "Passed"
            else:
                dq_status = "Failed"

            details = (
                f"{failed_records} records failed out of "
                f"{records_checked} records checked."
            )

            # Save results in MySQL
            insert_query = """
                INSERT INTO dq_results
                (
                    check_name,
                    table_name,
                    records_checked,
                    failed_records,
                    dq_status,
                    details
                )
                VALUES (%s, %s, %s, %s, %s, %s)
            """

            cursor.execute(
                insert_query,
                (
                    check["name"],
                    check["table"],
                    records_checked,
                    failed_records,
                    dq_status,
                    details
                )
            )

            print(
                f"{check['name']}: {dq_status} "
                f"({failed_records} failures)"
            )

        connection.commit()

        print("\nData Quality Monitoring Completed!")

    except Exception:

        connection.rollback()
        raise

    finally:

        cursor.close()
        connection.close()


if __name__ == "__main__":
    run_data_quality_checks()
