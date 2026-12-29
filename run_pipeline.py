
from python.report_generator import generate_reports
from python.data_quality import run_data_quality_checks
from python.ai_investigator import run_ai_investigation


def run_pipeline():

    print("\n========== AI SQL ANALYTICS PIPELINE STARTED ==========\n")

    try:
        print("STEP 1: Generating SQL Reports...")
        generate_reports()

        print("\nSTEP 2: Running Data Quality Checks...")
        run_data_quality_checks()

        print("\nSTEP 3: Running AI Failure Investigation...")
        run_ai_investigation()

        print("\n========== PIPELINE COMPLETED SUCCESSFULLY ==========")

    except Exception as error:
        print("\nPIPELINE FAILED!")
        print("Error:", error)


if __name__ == "__main__":
    run_pipeline()
