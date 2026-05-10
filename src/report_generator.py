import pandas as pd
from datetime import datetime

def generate_report(report_data):

    df = pd.DataFrame(report_data)

    filename = f"outputs/email_report.csv"

    df.to_csv(filename, index=False)

    print(f"Report generated: {filename}")