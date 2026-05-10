import pandas as pd
import schedule
import time

from src.template_manager import *
from src.email_sender import *
from src.report_generator import *
from src.utils import *

report_data = []

def process_emails():

    contacts = pd.read_csv("data/contacts.csv")
    reminders = pd.read_csv("data/reminders.csv")

    template = load_template("templates/reminder_template.txt")

    for _, row in contacts.iterrows():

        name = row["name"]
        email = row["email"]

        reminder_message = reminders.iloc[0]["message"]

        body = personalize_template(
            template,
            name,
            reminder_message
        )

        status = send_email(
            email,
            "Reminder Notification",
            body
        )

        log_message(f"{email} - {status}")

        report_data.append({
            "name": name,
            "email": email,
            "status": status
        })

    generate_report(report_data)

def start_scheduler():

    schedule.every(1).minutes.do(process_emails)

    print("Scheduler started...")

    while True:
        schedule.run_pending()
        time.sleep(1)