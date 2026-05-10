import smtplib
import time
import pandas as pd
import requests
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from io import StringIO

# ----------------- CONFIGURATION -----------------
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_ADDRESS = "pratikumeshpawar@gmail.com"
EMAIL_PASSWORD = "kwymgirwphuqncfs"   # App password (no spaces)

# Sender display name and subject
SENDER_NAME = "APARAITECH SOFTWARE"
SUBJECT = "Aparaitech - Live Industry Project Program 10k to 15k stipend"

# Google Sheet published CSV URL
CSV_URL = "https://docs.google.com/spreadsheets/d/1VolJyRNLkEi2Pj_IeOiRTLf0-JZI1Wnu5cR9FRBm480/export?format=csv"

TEST_MODE = False          # Set to False to send real emails
DELAY_BETWEEN_EMAILS = 2
MAX_EMAILS_PER_RUN =1000

# HTML email template – with professional animations
BODY_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Live Industry Project Program</title>
    <style>
        /* Base styles + animations */
        body, table, td, a { -webkit-text-size-adjust: 100%; -ms-text-size-adjust: 100%; }
        table, td { mso-table-lspace: 0pt; mso-table-rspace: 0pt; }
        img { -ms-interpolation-mode: bicubic; border: 0; height: auto; line-height: 100%; outline: none; text-decoration: none; }
        body {
            height: 100% !important;
            margin: 0 !important;
            padding: 0 !important;
            width: 100% !important;
            font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
            background-color: #f4f7f6;
            color: #333333;
        }

        /* Fade-in slide-up animation (supported in many email clients) */
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .email-container {
            max-width: 600px;
            margin: 0 auto;
            background-color: #ffffff;
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 4px 12px rgba(0,0,0,0.05);
            animation: fadeInUp 0.6s ease-out;
        }

        .header {
            background-color: #003366;
            padding: 30px 20px;
            text-align: center;
            transition: all 0.3s ease;
        }
        .header h1 {
            color: #ffffff;
            margin: 0;
            font-size: 28px;
            letter-spacing: 2px;
            text-transform: uppercase;
            transition: text-shadow 0.3s ease;
        }
        /* Subtle glow on header text (hover effect for clients that support it) */
        .header h1:hover {
            text-shadow: 0 0 8px rgba(255,255,255,0.5);
        }

        .content {
            padding: 40px 30px;
        }

        h2 {
            color: #003366;
            font-size: 22px;
            margin-top: 0;
            margin-bottom: 20px;
            text-align: center;
        }

        p {
            font-size: 15px;
            line-height: 1.6;
            margin-bottom: 20px;
            color: #555555;
        }

        .section-title {
            font-size: 16px;
            font-weight: bold;
            color: #003366;
            text-transform: uppercase;
            border-bottom: 2px solid #eeeeee;
            padding-bottom: 8px;
            margin-top: 30px;
            margin-bottom: 15px;
        }

        ul {
            padding-left: 20px;
            margin-bottom: 25px;
        }

        li {
            font-size: 15px;
            line-height: 1.6;
            color: #555555;
            margin-bottom: 10px;
        }

        /* Button with hover animation */
        .button-container {
            text-align: center;
            margin: 40px 0;
        }
        .button {
            background-color: #0056b3;
            color: #ffffff !important;
            text-decoration: none;
            padding: 14px 30px;
            border-radius: 4px;
            font-size: 16px;
            font-weight: bold;
            display: inline-block;
            transition: all 0.3s cubic-bezier(0.2, 0.9, 0.4, 1.1);
        }
        .button:hover {
            background-color: #003d80;
            transform: scale(1.03);
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        }

        .footer {
            background-color: #f4f7f6;
            padding: 25px 30px;
            text-align: center;
            border-top: 1px solid #e0e0e0;
        }
        .footer p {
            font-size: 13px;
            color: #777777;
            margin: 5px 0;
        }
        .footer a {
            color: #0056b3;
            text-decoration: none;
            transition: color 0.2s ease;
        }
        .footer a:hover {
            color: #003366;
            text-decoration: underline;
        }

        /* Responsive */
        @media only screen and (max-width: 480px) {
            .content, .footer { padding: 20px; }
            .header h1 { font-size: 24px; }
        }
    </style>
</head>
<body>
    <table role="presentation" border="0" cellpadding="0" cellspacing="0" width="100%">
        <tr>
            <td align="center" style="padding: 40px 10px;">
                <table role="presentation" border="0" cellpadding="0" cellspacing="0" class="email-container" width="100%">
                    <tr>
                        <td class="header">
                            <h1>Aparaitech</h1>
                        </td>
                    </tr>
                    <tr>
                        <td class="content">
                            <h2>Live Industry Project Program</h2>
                            
                            <p>Dear {{NAME}},</p>
                            
                            <p>At Aparaitech, we help students move beyond theory and gain real-world industry experience through structured live projects and expert mentorship. This program is designed for students serious about building practical skills, industry exposure, and long-term career growth.</p>

                            <div class="section-title">What You Will Gain</div>
                            <ul>
                                <li>10 structured live projects over 3 months</li>
                                <li>Mentorship aligned with MNC & industry workflows</li>
                                <li>Professional portfolio & certifications</li>
                                <li>Monthly stipend of 10k-15k based on performance</li>
                            </ul>

                            <div class="section-title">Performance-Based Outcomes (70% & Above)</div>
                            <ul>
                                <li>Work Opportunity at Aparaitech</li>
                                <li>Direct HR Interaction (No Screening Round)</li>
                                <li>Experience Letter & LOR</li>
                                <li>Advanced Industry Exposure & Career Guidance</li>
                            </ul>

                            <div class="button-container">
                                <a href="https://forms.gle/x4NBLrCKgGUYP7Hc6" class="button">Register Now</a>
                            </div>

                            <p style="text-align: center; font-size: 14px;"><strong>Limited registrations available. Early applicants receive priority.</strong></p>
                            
                            <p style="text-align: center; font-size: 14px;">Need assistance? Our team is here to help.</p>
                        </td>
                    </tr>
                    <tr>
                        <td class="footer">
                            <p>
                                <a href="https://linkedin.com/company/aparaitech">linkedin.com/company/aparaitech</a> | 
                                <a href="http://www.aparaitech.org">www.aparaitech.org</a>
                            </p>
                            <p>+91 9110406075 | <a href="mailto:info.aparaitech@gmail.com">info.aparaitech@gmail.com</a></p>
                        </td>
                    </tr>
                </table>
            </td>
        </tr>
    </table>
</body>
</html>"""

# -------------------------------------------------

def clean_column_names(df):
    df.columns = df.columns.str.replace('\n', '').str.strip()
    return df

def get_recipients_from_csv(csv_url):
    """Returns list of tuples (name, email)."""
    try:
        response = requests.get(csv_url)
        response.raise_for_status()
        data = StringIO(response.text)
        df = pd.read_csv(data)
        df = clean_column_names(df)

        print(f"📋 Found columns: {list(df.columns)}")

        # Identify email column
        email_col = None
        for col in df.columns:
            if 'mail' in col.lower() or 'email' in col.lower():
                email_col = col
                break

        # Identify name column
        name_col = None
        for col in df.columns:
            if 'name' in col.lower():
                name_col = col
                break

        if not email_col:
            print(f"⚠️ Could not auto-detect email column. Available columns: {list(df.columns)}")
            return []

        print(f"✅ Using email column: '{email_col}'")
        if name_col:
            print(f"✅ Using name column: '{name_col}'")
        else:
            print("⚠️ No name column found – will use generic 'Student'")

        # Build list of (name, email)
        recipients = []
        for _, row in df.iterrows():
            email = str(row[email_col]).strip().lower() if pd.notna(row[email_col]) else ""
            if email and '@' in email:
                name = str(row[name_col]).strip() if name_col and pd.notna(row[name_col]) else "Student"
                recipients.append((name, email))

        recipients = recipients[:MAX_EMAILS_PER_RUN]
        print(f"✅ Found {len(recipients)} valid recipients (limited to {MAX_EMAILS_PER_RUN} per run).")
        return recipients
    except Exception as e:
        print(f"❌ Error reading CSV: {e}")
        return []

def send_email(to_name: str, to_addr: str, from_addr: str, password: str) -> bool:
    """Send personalized email to a recipient."""
    msg = MIMEMultipart()
    msg['From'] = f"{SENDER_NAME} <{from_addr}>"
    msg['To'] = to_addr
    msg['Subject'] = SUBJECT

    # Replace placeholder with actual name
    personalized_body = BODY_TEMPLATE.replace("{{NAME}}", to_name)
    msg.attach(MIMEText(personalized_body, 'html'))

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(from_addr, password)
            server.send_message(msg)
        print(f"✓ Sent to {to_name} <{to_addr}>")
        return True
    except smtplib.SMTPAuthenticationError as e:
        print(f"✗ AUTHENTICATION FAILED: {e}")
        print("   ➜ Your App Password is incorrect or has spaces.")
        print("   ➜ Regenerate it at https://myaccount.google.com/apppasswords")
        return False
    except Exception as e:
        print(f"✗ Failed to {to_addr}: {e}")
        return False

def send_bulk_emails(recipient_list, from_addr, password, delay):
    if TEST_MODE:
        print("\n🔍 TEST MODE ENABLED - No emails will be sent.")
        print("   First 5 recipients:")
        for name, email in recipient_list[:5]:
            print(f"      {name} <{email}>")
        print(f"   Total recipients: {len(recipient_list)}")
        return

    success = 0
    total = len(recipient_list)
    print(f"\n📧 Starting to send {total} emails...\n")

    for idx, (name, email) in enumerate(recipient_list, 1):
        if send_email(name, email, from_addr, password):
            success += 1

        if idx % 50 == 0:
            print(f"Progress: {idx}/{total} emails processed. Success rate: {success}/{idx}")

        if delay > 0:
            time.sleep(delay)

    print(f"\n✅ Completed: {success} out of {total} emails sent successfully.")

if __name__ == "__main__":
    print("📊 Reading email list from published Google Sheet CSV...")
    RECIPIENTS = get_recipients_from_csv(CSV_URL)

    if not RECIPIENTS:
        print("⚠️ No valid recipients found. Please check your sheet and CSV publishing.")
        exit()

    print(f"\n📋 Found {len(RECIPIENTS)} recipients.")
    if TEST_MODE:
        print("\n🔍 Running in TEST MODE. Set TEST_MODE = False to send real emails.")
    else:
        confirm = input(f"⚠️ You are about to send {len(RECIPIENTS)} REAL emails via {SMTP_SERVER}. Continue? (yes/no): ").strip().lower()
        if confirm != 'yes':
            print("❌ Aborted.")
            exit()

    send_bulk_emails(RECIPIENTS, EMAIL_ADDRESS, EMAIL_PASSWORD, DELAY_BETWEEN_EMAILS)