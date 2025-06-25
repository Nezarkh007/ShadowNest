import smtplib
import os
import json
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from datetime import datetime

# === CONFIG ===
EMAIL_SENDER = "your_email@gmail.com"              # 👈 Your sending Gmail
EMAIL_PASSWORD = "your_app_password_here"           # 👈 App password (not Gmail password)
EMAIL_RECEIVER = "your_other_email@gmail.com"
LOG_FILE = "logs/session_01.json"

def trigger_alert(alert_type, cmd, cwd, log_path):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    subject = f"[ALERT] Suspicious Command Detected: {cmd}"
    body = f"""
🚨 Honeypot Telepath Alert 🚨

Timestamp: {now}
Suspicious Command: {cmd}
Directory: {cwd}
Alert Type: {alert_type.upper()}

Full session log is attached.
    """

    send_email_with_log(subject, body, LOG_FILE)

def send_email_with_log(subject, body, log_path):
    msg = MIMEMultipart()
    msg["From"] = EMAIL_SENDER
    msg["To"] = EMAIL_RECEIVER
    msg["Subject"] = subject

    msg.attach(MIMEText(body, "plain"))

    if os.path.exists(log_path):
        with open(log_path, "rb") as f:
            part = MIMEApplication(f.read(), Name=os.path.basename(log_path))
            part['Content-Disposition'] = f'attachment; filename="{os.path.basename(log_path)}"'
            msg.attach(part)
    else:
        msg.attach(MIMEText("\n(No log file found to attach.)", "plain"))

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(EMAIL_SENDER, EMAIL_PASSWORD)
            server.send_message(msg)
        print("[✔] Alert sent to email successfully.")
    except Exception as e:
        print("[✖] Failed to send alert:", str(e))
