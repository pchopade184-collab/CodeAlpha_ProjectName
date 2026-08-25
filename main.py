from pathlib import Path
import subprocess
import sys

PROJECT_FOLDER = Path(__file__).resolve().parent


def run_script(script_name):
    """Run a Python script from the project folder and print progress."""
    script_path = PROJECT_FOLDER / script_name
    print(f"\n--- Running {script_name} ---")
    subprocess.run([sys.executable, str(script_path)], check=True)


if __name__ == "__main__":
    print("Book Data Web Scraping Project")
    print("Starting full workflow...")

    run_script("scraping.py")
    run_script("eda.py")
    run_script("visualization.py")

    print("\nProject workflow completed successfully.")
