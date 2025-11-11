import csv
from datetime import datetime

def log_entry(text, mood):
    with open('data/mood_logs.csv', 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([datetime.now(), text, mood])
