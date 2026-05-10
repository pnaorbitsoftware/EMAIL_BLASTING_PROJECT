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
SUBJECT = "Custom Software Solutions for Your Business – From Concept to Code"

CSV_URL = "https://docs.google.com/spreadsheets/d/1VolJyRNLkEi2Pj_IeOiRTLf0-JZI1Wnu5cR9FRBm480/export?format=csv"

TEST_MODE = False
DELAY_BETWEEN_EMAILS = 2
MAX_EMAILS_PER_RUN = 1000

# ------------- HTML TEMPLATE (correctly closed) -------------
BODY_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>APARAITECH – Custom Software Solutions</title>
    <style>
        /* all your CSS – same as you have */
        body, table, td, a { -webkit-text-size-adjust: 100%; -ms-text-size-adjust: 100%; }
        table, td { mso-table-lspace: 0pt; mso-table-rspace: 0pt; }
        img { -ms-interpolation-mode: bicubic; border: 0; height: auto; line-height: 100%; outline: none; text-decoration: none; }
        body {
            height: 100% !important;
            margin: 0 !important;
            padding: 0 !important;
            width: 100% !important;
            font-family: 'Inter', 'Helvetica Neue', Helvetica, Arial, sans-serif;
            background-color: #f1f5f9;
            color: #0f172a;
        }
        @keyframes fadeSlideUp {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        .email-container {
            max-width: 600px;
            margin: 0 auto;
            background-color: #ffffff;
            border-radius: 24px;
            overflow: hidden;
            box-shadow: 0 25px 40px -12px rgba(0,0,0,0.15);
            animation: fadeSlideUp 0.5s ease-out;
        }
        .header {
            background: linear-gradient(135deg, #0b2b4f 0%, #1a4a7a 100%);
            padding: 40px 30px 35px;
            text-align: center;
        }
        .header h1 {
            color: #ffffff;
            margin: 0;
            font-size: 34px;
            font-weight: 700;
            letter-spacing: -0.5px;
        }
        .header .tagline {
            color: #cbd5e6;
            font-size: 16px;
            margin-top: 8px;
            font-weight: 400;
        }
        .content {
            padding: 40px 35px;
        }
        h2 {
            color: #0b2b4f;
            font-size: 26px;
            margin-top: 0;
            margin-bottom: 20px;
            font-weight: 700;
            line-height: 1.3;
        }
        .intro-text {
            font-size: 16px;
            line-height: 1.6;
            color: #334155;
            margin-bottom: 30px;
        }
        .highlight-card {
            background: #eef2ff;
            border-radius: 16px;
            padding: 20px 25px;
            margin: 30px 0;
            border-left: 5px solid #1e88e5;
            box-shadow: 0 2px 8px rgba(0,0,0,0.03);
        }
        .highlight-card p {
            margin: 0;
            font-weight: 500;
            color: #0c4a6e;
        }
        .service-grid {
            display: flex;
            flex-wrap: wrap;
            gap: 20px;
            margin: 30px 0;
        }
        .service-item {
            background: #f8fafc;
            border-radius: 16px;
            padding: 18px;
            flex: 1 1 calc(50% - 20px);
            border: 1px solid #e2e8f0;
            transition: all 0.2s ease;
        }
        .service-item strong {
            font-size: 18px;
            color: #0b2b4f;
            display: block;
            margin-bottom: 8px;
        }
        .service-item span {
            font-size: 14px;
            color: #475569;
            line-height: 1.5;
        }
        .projects-section {
            margin: 40px 0 20px;
        }
        .project-card {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 16px;
            padding: 18px;
            margin-bottom: 16px;
            box-shadow: 0 1px 2px rgba(0,0,0,0.05);
        }
        .project-title {
            font-size: 18px;
            font-weight: 700;
            color: #0b2b4f;
            margin-bottom: 6px;
        }
        .project-link {
            display: inline-block;
            margin-top: 10px;
            color: #1e88e5;
            text-decoration: none;
            font-weight: 500;
            font-size: 14px;
        }
        .project-link:hover {
            text-decoration: underline;
        }
        .cta-button {
            background-color: #1e88e5;
            color: #ffffff !important;
            text-decoration: none;
            padding: 14px 32px;
            border-radius: 40px;
            font-weight: 600;
            font-size: 16px;
            display: inline-block;
            transition: 0.2s;
            box-shadow: 0 4px 8px rgba(0,0,0,0.05);
        }
        .cta-button:hover {
            background-color: #0b5e9e;
            transform: scale(1.02);
        }
        .footer {
            background-color: #f8fafc;
            padding: 25px 35px;
            text-align: center;
            border-top: 1px solid #e2e8f0;
        }
        .footer p {
            font-size: 13px;
            color: #64748b;
            margin: 6px 0;
        }
        .footer a {
            color: #1e88e5;
            text-decoration: none;
        }
        .footer a:hover {
            text-decoration: underline;
        }
        @media only screen and (max-width: 480px) {
            .content, .footer { padding: 25px 20px; }
            .service-item { flex: 1 1 100%; }
            h2 { font-size: 22px; }
        }
    </style>
</head>
<body>
    <table role="presentation" border="0" cellpadding="0" cellspacing="0" width="100%">
        <tr>
            <td align="center" style="padding: 40px 15px;">
                <table role="presentation" border="0" cellpadding="0" cellspacing="0" class="email-container" width="100%">
                    <tr>
                        <td class="header">
                            <h1>APARAITECH</h1>
                            <div class="tagline">Software as a Service · Enterprise Solutions</div>
                          </td>
                    </tr>
                    <tr>
                        <td class="content">
                            <h2>Let’s build your next software solution</h2>
                            <p class="intro-text">Dear {{CLIENT_NAME}},</p>
                            <p class="intro-text">At <strong>APARAITECH SOFTWARE</strong>, we transform ideas into scalable, high‑performance software. Whether you need a custom CRM, a data‑driven dashboard, a mobile app, or full‑stack automation – our team delivers enterprise‑grade solutions tailored to your business.</p>
                            
                            <div class="highlight-card">
                                <p>🎯 Tell us your requirements – and we’ll provide a no‑obligation roadmap + quote within 48 hours.</p>
                            </div>
                            
                            <div style="margin: 10px 0 5px;">
                                <strong>🔹 Our core expertise includes:</strong>
                            </div>
                            <div class="service-grid">
                                <div class="service-item">
                                    <strong>📊 Custom SaaS Platforms</strong>
                                    <span>Subscription‑based web apps, multi‑tenant architecture.</span>
                                </div>
                                <div class="service-item">
                                    <strong>📱 Mobile & Web Apps</strong>
                                    <span>React, Angular, Flutter, Node.js, Python/Django.</span>
                                </div>
                                <div class="service-item">
                                    <strong>☁️ Cloud & DevOps</strong>
                                    <span>AWS, Azure, GCP – auto‑scaling, secure deployments.</span>
                                </div>
                                <div class="service-item">
                                    <strong>🔌 API & Integrations</strong>
                                    <span>Connect ERPs, CRMs, payment gateways, third‑party tools.</span>
                                </div>
                            </div>

                            <div class="projects-section">
                                <div style="margin: 10px 0 15px;">
                                    <strong>🏆 Recently completed projects – live for clients</strong>
                                </div>
                                <div class="project-card">
                                    <div class="project-title">📚 LMS Platform</div>
                                    <div>Learning Management System for training institutes.</div>
                                    <a href="http://lms.aparaitech.org" class="project-link" target="_blank">Visit Project →</a>
                                </div>
                                <div class="project-card">
                                    <div class="project-title">🪑 Interior Design Portfolio</div>
                                    <div>Showcase for interior designers with admin dashboard.</div>
                                    <a href="https://interior.aparaitech.org" class="project-link" target="_blank">Visit Project →</a>
                                </div>
                                <div class="project-card">
                                    <div class="project-title">👥 Employee Attendance System</div>
                                    <div>Biometric & web‑based attendance for enterprises.</div>
                                    <a href="https://empattendance.aparaitech.org" class="project-link" target="_blank">Visit Project →</a>
                                </div>
                                <div class="project-card">
                                    <div class="project-title">🧪 Test & QA Suite</div>
                                    <div>Automated testing platform for quality assurance.</div>
                                    <a href="https://test.aparaitech.org" class="project-link" target="_blank">Visit Project →</a>
                                </div>
                                <div class="project-card">
                                    <div class="project-title">🎓 Alumni Network Portal</div>
                                    <div>Community platform for SVP college alumni.</div>
                                    <a href="http://svpmalumni.aparaitech.org" class="project-link" target="_blank">Visit Project →</a>
                                </div>
                            </div>
                            
                            <p style="margin-top: 20px;">We work with startups, SMEs, and enterprises – offering flexible engagement models (fixed‑price, dedicated team, or time‑&‑materials).</p>
                            
                            <div style="text-align: center; margin: 40px 0 20px;">
                                <a href="https://forms.gle/7z1ytGekrB8VSVTf8" class="cta-button">📅 Schedule a free consultation</a>
                            </div>
                            <p style="text-align: center; font-size: 14px; color: #475569;">Or simply reply to this email with a brief of your requirements.</p>
                        </td>
                    </tr>
                    <tr>
                        <td class="footer">
                            <p><strong>APARAITECH SOFTWARE</strong> – From concept to code, we deliver.</p>
                            <p>📍 Pune, India | 🌐 <a href="http://www.aparaitech.org">www.aparaitech.org</a></p>
                            <p>📞 +91 8261840199 | ✉️ <a href="mailto:info@aparaitech@gmail.com">info@aparaitech@gmail.com</a></p>
                            <p style="font-size: 12px; margin-top: 15px;">You are receiving this because your business may benefit from our software expertise. <a href="#">Unsubscribe</a> (we will never spam).</p>
                        </td>
                    </tr>
                </table>
            </tr>
        </table>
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
            print("⚠️ No name column found – will use generic 'Client'")

        recipients = []
        for _, row in df.iterrows():
            email = str(row[email_col]).strip().lower() if pd.notna(row[email_col]) else ""
            if email and '@' in email:
                name = str(row[name_col]).strip() if name_col and pd.notna(row[name_col]) else "Client"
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

    # ✅ Fixed: replaces the correct placeholder
    personalized_body = BODY_TEMPLATE.replace("{{CLIENT_NAME}}", to_name)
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