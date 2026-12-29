
import os
import json
import logging
import winreg

from google import genai
from google.genai import types

from python.db_connection import create_connection


MODEL_NAME = "gemini-3.5-flash-lite"


# Create logs folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_FOLDER = os.path.join(BASE_DIR, "logs")
os.makedirs(LOG_FOLDER, exist_ok=True)

logging.basicConfig(
    filename=os.path.join(LOG_FOLDER, "ai_investigator.log"),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# Load Gemini API key
def get_api_key():
    api_key = os.getenv("GOOGLE_API_KEY")

    if api_key:
        return api_key

    try:
        with winreg.OpenKey(
            winreg.HKEY_CURRENT_USER, "Environment"
        ) as key:
            api_key, _ = winreg.QueryValueEx(
                key, "GOOGLE_API_KEY"
            )

        os.environ["GOOGLE_API_KEY"] = api_key
        return api_key

    except FileNotFoundError:
        raise ValueError(
            "Gemini API key not found in Windows user environment."
        )


# Create Gemini client
def create_ai_client():
    api_key = get_api_key()

    retry_options = types.HttpRetryOptions(
        attempts=3,
        initial_delay=1.0,
        max_delay=8.0,
        http_status_codes=[408, 429, 500, 502, 503, 504, 529]
    )

    return genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(
            timeout=60000,
            retry_options=retry_options
        )
    )


# Investigate one data quality failure
def investigate_failure(
    client,
    check_name,
    table_name,
    records_checked,
    failed_records,
    details
):

    prompt = f"""
You are a senior SQL data quality analyst.

Investigate the following data quality failure.

Check name: {check_name}
Table name: {table_name}
Records checked: {records_checked}
Failed records: {failed_records}
Failure details: {details}

Explain:
1. The likely root cause.
2. The business impact.
3. A practical suggested action.

Do not invent facts. Clearly mention when the exact cause
cannot be confirmed from the available information.

Return valid JSON with these three fields:
root_cause
business_impact
suggested_action
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": {
                "type": "OBJECT",
                "properties": {
                    "root_cause": {"type": "STRING"},
                    "business_impact": {"type": "STRING"},
                    "suggested_action": {"type": "STRING"}
                },
                "required": [
                    "root_cause",
                    "business_impact",
                    "suggested_action"
                ]
            }
        }
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    result = json.loads(response.text)

    required_fields = [
        "root_cause",
        "business_impact",
        "suggested_action"
    ]

    for field in required_fields:
        if not isinstance(result.get(field), str) or not result[field].strip():
            raise ValueError(f"Gemini response is missing: {field}")

    return result


# Main investigation process
def run_ai_investigation():

    connection = None
    cursor = None

    try:
        print("\nInitializing Gemini AI...")

        client = create_ai_client()
        print("Gemini connected successfully!")

        connection = create_connection()
        cursor = connection.cursor()

        print("Checking for new data quality failures...")

        cursor.execute("""
            SELECT
                dq_results.dq_id,
                dq_results.check_name,
                dq_results.table_name,
                dq_results.records_checked,
                dq_results.failed_records,
                dq_results.details
            FROM dq_results
            LEFT JOIN ai_investigations
                ON dq_results.dq_id = ai_investigations.dq_id
            WHERE dq_results.dq_status = 'Failed'
              AND ai_investigations.investigation_id IS NULL
        """)

        failures = cursor.fetchall()

        if not failures:
            print("No new data quality failures found.")
            return

        total = len(failures)
        successful = 0
        failed = 0

        print(f"Found {total} failure(s) to investigate.")

        for failure in failures:

            dq_id = failure[0]
            check_name = failure[1]
            table_name = failure[2]
            records_checked = failure[3]
            failed_records = failure[4]
            details = failure[5]

            print(f"\nInvestigating: {check_name}")

            try:
                ai_result = investigate_failure(
                    client,
                    check_name,
                    table_name,
                    records_checked,
                    failed_records,
                    details
                )

                explanation = (
                    "Root cause: " + ai_result["root_cause"]
                    + "\nBusiness impact: " + ai_result["business_impact"]
                )

                cursor.execute("""
                    INSERT INTO ai_investigations
                    (
                        dq_id,
                        error_type,
                        error_description,
                        ai_explanation,
                        suggested_action,
                        investigation_status
                    )
                    VALUES (%s, %s, %s, %s, %s, 'Pending')
                """, (
                    dq_id,
                    check_name,
                    str(details),
                    explanation,
                    ai_result["suggested_action"]
                ))

                connection.commit()

                successful += 1

                print("AI investigation completed and saved!")

                logging.info(
                    "Investigation completed for DQ ID %s",
                    dq_id
                )

            except Exception as error:

                connection.rollback()
                failed += 1

                print(f"Investigation failed: {error}")

                logging.exception(
                    "Investigation failed for DQ ID %s",
                    dq_id
                )

                continue

        print("\n========== INVESTIGATION SUMMARY ==========")
        print(f"Total failures: {total}")
        print(f"Successful investigations: {successful}")
        print(f"Failed investigations: {failed}")
        print("============================================")

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()


if __name__ == "__main__":

    print("Running AI investigation...")

    try:
        run_ai_investigation()

    except Exception as error:
        print(f"\nAI INVESTIGATION ERROR: {error}")
        logging.exception("AI investigation process failed")
