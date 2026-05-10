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
EMAIL_PASSWORD = "kwymgirwphuqncfs"

SENDER_NAME = "APARAITECH SOFTWARE"
SUBJECT = "LMS 2.0 Upgrade – Temporary Downtime Notice"

CSV_URL = "https://docs.google.com/spreadsheets/d/1VolJyRNLkEi2Pj_IeOiRTLf0-JZI1Wnu5cR9FRBm480/export?format=csv"

TEST_MODE = False
DELAY_BETWEEN_EMAILS = 2
MAX_EMAILS_PER_RUN = 1000

# ------------- HTML TEMPLATE (properly closed) -------------
BODY_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=yes">
    <title>Aparaitech LMS | Portal upgrade 2.0 – temporary downtime</title>
    <style>
        /* Reset & email-safe */
        body, table, td, a {
            -webkit-text-size-adjust: 100%;
            -ms-text-size-adjust: 100%;
        }
        table, td {
            mso-table-lspace: 0pt;
            mso-table-rspace: 0pt;
        }
        img {
            -ms-interpolation-mode: bicubic;
            border: 0;
            height: auto;
            line-height: 100%;
            outline: none;
            text-decoration: none;
        }
        body {
            height: 100% !important;
            margin: 0 !important;
            padding: 0 !important;
            width: 100% !important;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Helvetica, Arial, sans-serif;
            background-color: #f0f4f9;
            color: #1e293b;
            -webkit-font-smoothing: antialiased;
        }
        .main-card {
            max-width: 580px;
            margin: 0 auto;
            background: #ffffff;
            border-radius: 32px;
            overflow: hidden;
            box-shadow: 0 16px 32px -12px rgba(0,0,0,0.12);
        }
        .top-badge {
            height: 6px;
            background: linear-gradient(90deg, #1a4c7a, #2c6e9e, #1a73e8);
        }
        .header-area {
            padding: 32px 28px 12px 28px;
            text-align: center;
            background: #ffffff;
        }
        .lms-brand {
            font-size: 30px;
            font-weight: 800;
            letter-spacing: -0.4px;
            color: #0a2b44;
            margin: 0;
        }
        .lms-sub {
            font-size: 13px;
            font-weight: 500;
            color: #64748b;
            margin-top: 6px;
        }
        .content-pad {
            padding: 16px 28px 32px;
        }
        .greeting {
            font-size: 20px;
            font-weight: 600;
            color: #0a2b44;
            margin-bottom: 12px;
        }
        p {
            font-size: 15px;
            line-height: 1.55;
            color: #2d3a4b;
            margin-bottom: 20px;
        }
        .update-card {
            background: #fef9e6;
            border-radius: 24px;
            padding: 20px 24px;
            margin: 20px 0 24px;
            border-left: 5px solid #f9a826;
        }
        .update-title {
            font-size: 18px;
            font-weight: 700;
            color: #9b5e00;
            margin-bottom: 10px;
            display: flex;
            align-items: center;
            gap: 8px;
            flex-wrap: wrap;
        }
        .downtime-badge {
            background: #0a2b44;
            color: white;
            padding: 4px 14px;
            border-radius: 40px;
            font-size: 13px;
            font-weight: 600;
        }
        .timeline-box {
            background: #f0f7fc;
            border-radius: 20px;
            padding: 16px 20px;
            margin: 16px 0 20px;
        }
        .flex-stats {
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            gap: 12px;
            margin-top: 12px;
        }
        .stat-item {
            background: white;
            border-radius: 20px;
            padding: 10px 12px;
            text-align: center;
            flex: 1;
            box-shadow: 0 1px 2px rgba(0,0,0,0.05);
        }
        .stat-number {
            font-size: 24px;
            font-weight: 800;
            color: #1a73e8;
        }
        .stat-label {
            font-size: 12px;
            font-weight: 600;
            color: #4a627a;
        }
        .project-note {
            background: #eaf7e6;
            border-radius: 20px;
            padding: 12px 20px;
            margin: 20px 0 12px;
            font-size: 14px;
            font-weight: 500;
            color: #1e6f3f;
        }
        .check-list {
            list-style: none;
            padding: 0;
            margin: 12px 0 8px;
        }
        .check-list li {
            display: flex;
            align-items: flex-start;
            gap: 12px;
            margin-bottom: 14px;
            font-size: 14px;
        }
        .check-icon {
            background: #e6f4ea;
            border-radius: 50%;
            width: 20px;
            height: 20px;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            flex-shrink: 0;
            color: #137333;
            font-size: 12px;
            font-weight: bold;
        }
        .check-icon::before {
            content: "✓";
        }
        .support-link {
            color: #1a73e8;
            text-decoration: none;
            font-weight: 500;
        }
        .footer-area {
            background: #f9fbfd;
            padding: 22px 28px 24px;
            text-align: center;
            border-top: 1px solid #e9edf2;
        }
        hr {
            width: 40px;
            margin: 16px auto;
            border: none;
            height: 1px;
            background: #dce5ef;
        }
        @media only screen and (max-width: 520px) {
            .content-pad {
                padding: 12px 20px 24px;
            }
            .header-area {
                padding: 24px 20px 8px;
            }
            .lms-brand {
                font-size: 26px;
            }
            .stat-number {
                font-size: 20px;
            }
            .flex-stats {
                flex-direction: column;
            }
        }
    </style>
</head>
<body>
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background-color:#f0f4f9;">
        <tr>
            <td align="center" style="padding: 36px 16px;">
                <table role="presentation" width="100%" cellpadding="0" cellspacing="0" class="main-card" style="max-width:580px; width:100%;">
                    <tr><td class="top-badge"></td></tr>
                    <tr>
                        <td class="header-area">
                            <div class="lms-brand">APARAITECH LMS</div>
                            <div class="lms-sub">live industry project · learning management</div>
                          </td>
                      </tr>
                    <tr>
                        <td class="content-pad">
                            <div class="greeting">Dear {{STUDENT_NAME}},</div>
                            <p>We are excited to announce that <strong>APARAITECH LMS is moving to version 2.0</strong> – a major upgrade designed to enhance live project collaboration, mentor dashboards, and real-time progress tracking. As part of this transformation, the portal will be temporarily offline for <strong>2–3 days</strong>.</p>
                            
                            <div class="update-card">
                                <div class="update-title">
                                    🔄 Portal upgrade 2.0 in progress
                                    <span class="downtime-badge">scheduled downtime</span>
                                </div>
                                <p style="margin-bottom: 0; font-weight: 500;">The LMS will not be accessible starting from <strong>May 10, 2026 (8:00 AM IST)</strong> until <strong>May 12–13, 2026</strong>. We are working actively to bring you a faster, smarter learning environment.</p>
                            </div>
                            
                            <div class="timeline-box">
                                <strong>📆 Expected restoration timeline</strong>
                                <div class="flex-stats">
                                    <div class="stat-item"><div class="stat-number">Day 1-2</div><div class="stat-label">Migration & core updates</div></div>
                                    <div class="stat-item"><div class="stat-number">Day 3</div><div class="stat-label">Testing & stabilization</div></div>
                                    <div class="stat-item"><div class="stat-number">✅ by 72h</div><div class="stat-label">Full access restored</div></div>
                                </div>
                                <p style="font-size:13px; margin:12px 0 0;">Status updates will be shared via email and <a href="http://lms.aparaitech.org/status" style="color:#1a73e8;">lms.aparaitech.org/status</a>.</p>
                            </div>
                            
                            <div class="project-note">
                                💼 <strong>Live projects continue – no data loss</strong><br>
                                All your submitted work, project milestones, and mentor feedback are safely preserved. The upgrade will not affect your progress; once the portal is back, you will resume exactly where you left off.
                            </div>
                            
                            <p><strong>✨ What's new in LMS 2.0?</strong></p>
                            <ul class="check-list">
                                <li><span class="check-icon"></span> <span><strong>Redesigned project dashboard</strong> – real-time code reviews & CI/CD previews</span></li>
                                <li><span class="check-icon"></span> <span><strong>AI-powered mentor suggestions</strong> for live project roadmaps</span></li>
                                <li><span class="check-icon"></span> <span><strong>Mobile-responsive interface</strong> – learn & submit from anywhere</span></li>
                                <li><span class="check-icon"></span> <span><strong>Enhanced stipend tracking</strong> for MNC live projects</span></li>
                            </ul>
                            
                            <p><strong>⚠️ What should you do during downtime?</strong><br>
                            Continue your research, design docs, or local development. If you have an urgent submission, please email your mentor directly or reach support. All deadlines will be extended by 3 days automatically after restoration.</p>
                            
                            <div style="background:#fef1e0; border-radius:20px; padding:12px 20px; margin:20px 0;">
                                <p style="margin:0; font-weight:600;">📢 Thank you for your understanding</p>
                                <p style="margin:6px 0 0; font-size:13px;">We appreciate your patience, {{STUDENT_NAME}} – this upgrade ensures a world‑class live project experience. Our engineering team is working round the clock to minimise disruption.</p>
                            </div>
                            
                            <p style="text-align:center; font-size:13px; margin-top: 28px;">For urgent queries: <a href="mailto:lms-support@aparaitech.org" class="support-link">lms-support@aparaitech.org</a> | +91 9110406075</p>
                            <p style="font-size:12px; text-align:center; color:#5f7d9c; margin-top: 20px;">We will send a final confirmation email once the 2.0 portal is live. No action needed from your side – your projects remain intact.</p>
                          </td>
                      </tr>
                    <tr>
                        <td class="footer-area">
                            <div style="font-size:13px;">
                                <a href="http://www.aparaitech.org" style="color:#1a73e8; text-decoration:none;">aparaitech.org</a> &nbsp;|&nbsp;
                                <a href="mailto:info.aparaitech@gmail.com" style="color:#1a73e8; text-decoration:none;">support</a> &nbsp;|&nbsp;
                                <a href="#" style="color:#1a73e8; text-decoration:none;">status page</a>
                            </div>
                            <hr>
                            <p style="font-size:12px; color:#5e7a9a;">APARAITECH – live industry project program<br>Remote-first · empowering future engineers</p>
                            <p style="font-size:11px; color:#7e95b5;">You are receiving this because you are enrolled in a live project / LMS track.<br>We appreciate your cooperation during the 2.0 upgrade.</p>
                          </td>
                      </tr>
                </table>
                <p style="text-align:center; font-size:11px; color:#9bafcf; margin-top:20px;">🚀 LMS 2.0 – built for ambitious builders</p>
              </td>
          </tr>
    </table>
</body>
</html>
"""

# -------------------------------------------------

def clean_column_names(df):
    df.columns = df.columns.str.replace('\n', '').str.strip()
    return df

def get_recipients_from_csv(csv_url):
    """Returns list of tuples (name, email) from Google Sheet CSV."""
    try:
        response = requests.get(csv_url)
        response.raise_for_status()
        data = StringIO(response.text)
        df = pd.read_csv(data)
        df = clean_column_names(df)

        print(f"📋 Found columns: {list(df.columns)}")

        email_col = None
        for col in df.columns:
            if 'mail' in col.lower() or 'email' in col.lower():
                email_col = col
                break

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
    msg = MIMEMultipart()
    msg['From'] = f"{SENDER_NAME} <{from_addr}>"
    msg['To'] = to_addr
    msg['Subject'] = SUBJECT

    # Replace the placeholder {{STUDENT_NAME}} with actual student name
    personalized_body = BODY_TEMPLATE.replace("{{STUDENT_NAME}}", to_name)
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