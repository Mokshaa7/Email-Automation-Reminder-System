# Email Automation & Reminder System

## Overview
This project automates email reminders using Python.

## Features
- Email automation
- CSV contact handling
- Reminder scheduling
- SMTP email sending
- Logging
- CSV reporting
- Dry-run mode

## Tech Stack
- Python
- Pandas
- schedule
- smtplib

## Folder Structure
```text
src/
data/
templates/
logs/
outputs/
```

## Setup

```bash
pip install -r requirements.txt
```

## Environment Variables

Create `.env`

```env
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_password
```

## Run

```bash
python main.py
```

## Learning Outcomes
- Python automation
- SMTP
- scheduling
- logging
- file handling