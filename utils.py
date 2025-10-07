import smtplib
from email.message import EmailMessage
from config import MAIL_USERNAME, MAIL_PASSWORD

def send_email(to_email, subject, body):
    msg = EmailMessage()
    msg.set_content(body)
    msg['Subject'] = subject
    msg['From'] = MAIL_USERNAME
    msg['To'] = to_email

    try:
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login(MAIL_USERNAME, MAIL_PASSWORD)
            server.send_message(msg)
            print("Email sent!")
    except Exception as e:
        print(f"Failed to send email: {e}")

def send_sms(phone, message):
    # Placeholder for SMS logic
    print(f"SMS to {phone}: {message}")
