# import os, smtplib
# from email.mime.text import MIMEText

# def send_itinerary_email(to_email: str, html_body: str, subject: str = "Your Trip Itinerary"):
#     host = os.getenv("SMTP_HOST", "smtp.gmail.com")
#     port = int(os.getenv("SMTP_PORT", "587"))
#     user = os.getenv("SMTP_USER")
#     password = os.getenv("SMTP_PASS")
#     from_email = os.getenv("FROM_EMAIL", user)

#     if not (user and password):
#         print("⚠️ SMTP credentials missing, running in DEV MODE (no real email sent)")
#         print(f"TO: {to_email}\nSUBJECT: {subject}\nBODY PREVIEW:\n{html_body[:500]}")
#         return  # skip sending

#     msg = MIMEText(html_body, "html", "utf-8")
#     msg["Subject"] = subject
#     msg["From"] = from_email
#     msg["To"] = to_email

#     with smtplib.SMTP(host, port) as server:
#         server.starttls()
#         server.login(user, password)
#         server.send_message(msg)



# keyid = rzp_test_RNRSZQxAul6lND

# keysec = RTqB2EiyO6PoIPICumZXKuFV

import os
import smtplib
from email.mime.text import MIMEText


def send_itinerary_email(
    to_email: str,
    html_body: str,
    subject: str = "Your Trip Itinerary"
):
    """
    Sends an HTML itinerary email to the given user email.
    Uses Gmail SMTP with app password.
    """

    # Load credentials (env vars OR hardcoded fallback)
    user = os.getenv("SMTP_USER", "yoronaldo779@gmail.com")
    password = os.getenv("SMTP_PASS", "wjccailbgckqysvm")  # ⚠️ Use Gmail App Password, not real password
    host = os.getenv("SMTP_HOST", "smtp.gmail.com")
    port = int(os.getenv("SMTP_PORT", "587"))
    from_email = os.getenv("FROM_EMAIL", user)

    if not (user and password):
        print("⚠️ SMTP credentials missing, email not sent.")
        print(f"TO: {to_email}\nSUBJECT: {subject}\nBODY PREVIEW:\n{html_body[:500]}")
        return

    msg = MIMEText(html_body, "html", "utf-8")
    msg["Subject"] = subject
    msg["From"] = from_email
    msg["To"] = to_email

    try:
        with smtplib.SMTP(host, port) as connection:
            connection.starttls()
            connection.login(user=user, password=password)
            connection.sendmail(
                from_addr=from_email,
                to_addrs=[to_email],
                msg=msg.as_string()
            )
        print(f"✅ Itinerary email sent successfully to {to_email}")
    except Exception as e:
        print(f"❌ Failed to send email: {e}")
