import csv
from datetime import datetime
import os

HISTORY_FILE = "prompt_history.csv"

def log_prompt(prompt: str):
    """Log the user prompt with current timestamp to a CSV file."""
    os.makedirs("output", exist_ok=True)  # Make sure output folder exists
    history_path = os.path.join("output", HISTORY_FILE)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(history_path, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([timestamp, prompt])
