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
EMAIL_ADDRESS = "aparaitech@gmail.com"
EMAIL_PASSWORD = "yita qqfq coif nlml"   # App password (no spaces)

# Sender display name and subject
SENDER_NAME = "APARAITECH SOFTWARE"
SUBJECT = "Aparaitech - Live Industry Project Program 10k to 15k stipend"

# Google Sheet published CSV URL
CSV_URL = "https://docs.google.com/spreadsheets/d/1VolJyRNLkEi2Pj_IeOiRTLf0-JZI1Wnu5cR9FRBm480/export?format=csv"

TEST_MODE = False          # Set to False to send real emails
DELAY_BETWEEN_EMAILS = 2
MAX_EMAILS_PER_RUN = 1000

# HTML email template – clean, single doctype, uses {{STUDENT_NAME}}
BODY_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=yes">
    <title>APARAITECH – Student Industry Project Internship</title>
    <style>
        /* Reset & base */
        body, table, td, a { -webkit-text-size-adjust: 100%; -ms-text-size-adjust: 100%; }
        table, td { mso-table-lspace: 0pt; mso-table-rspace: 0pt; }
        img { -ms-interpolation-mode: bicubic; border: 0; height: auto; line-height: 100%; outline: none; text-decoration: none; }
        body {
            height: 100% !important;
            margin: 0 !important;
            padding: 0 !important;
            width: 100% !important;
            font-family: 'Inter', 'Helvetica Neue', Helvetica, Arial, sans-serif;
            background-color: #f0f4f9;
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
            border-radius: 28px;
            overflow: hidden;
            box-shadow: 0 25px 45px -12px rgba(0,0,0,0.2);
            animation: fadeSlideUp 0.5s ease-out;
        }
        .header {
            background: linear-gradient(135deg, #0a2540 0%, #1f6392 100%);
            padding: 38px 30px 32px;
            text-align: center;
        }
        .header h1 {
            color: #ffffff;
            margin: 0;
            font-size: 34px;
            font-weight: 800;
            letter-spacing: -0.4px;
        }
        .header .tagline {
            color: #d9e6f5;
            font-size: 16px;
            margin-top: 10px;
            font-weight: 600;
            background: rgba(255,255,255,0.12);
            display: inline-block;
            padding: 4px 20px;
            border-radius: 40px;
            backdrop-filter: blur(2px);
        }
        .content {
            padding: 42px 35px 35px;
        }
        h2 {
            color: #0a2540;
            font-size: 26px;
            margin-top: 0;
            margin-bottom: 18px;
            font-weight: 800;
            line-height: 1.3;
        }
        .intro-text {
            font-size: 16px;
            line-height: 1.55;
            color: #1e2a3e;
            margin-bottom: 20px;
        }
        .top-cta-bar {
            background: #f0f7fe;
            border-radius: 20px;
            padding: 16px 24px;
            margin: 0 0 28px 0;
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            justify-content: center;
            gap: 14px;
            border: 1px solid #cde3f5;
            text-align: center;
        }
        .top-cta-button {
            background-color: #1a6a9e;
            color: #ffffff !important;
            text-decoration: none;
            padding: 12px 32px;
            border-radius: 48px;
            font-weight: 800;
            font-size: 18px;
            display: inline-block;
            transition: 0.2s;
            box-shadow: 0 4px 10px rgba(0,0,0,0.1);
            letter-spacing: 0.5px;
            font-family: inherit;
        }
        .top-cta-button:hover {
            background-color: #0e4d72;
            transform: scale(1.02);
        }
        .stipend-card {
            background: linear-gradient(115deg, #eef5ff 0%, #ffffff 100%);
            border-radius: 24px;
            padding: 20px 28px;
            margin: 20px 0 25px;
            border: 1px solid #cddff7;
            box-shadow: 0 6px 14px rgba(0, 32, 64, 0.05);
            text-align: center;
        }
        .stipend-amount {
            font-size: 34px;
            font-weight: 800;
            color: #1a5d8f;
            line-height: 1.2;
        }
        .stipend-label {
            font-size: 15px;
            font-weight: 700;
            letter-spacing: 0.3px;
            color: #1a4b6e;
            text-transform: uppercase;
            margin-top: 8px;
        }
        .highlight-grid {
            display: flex;
            flex-wrap: wrap;
            gap: 18px;
            margin: 32px 0 20px;
        }
        .grid-item {
            background: #f9fcff;
            border-radius: 20px;
            padding: 18px 16px;
            flex: 1 1 calc(50% - 18px);
            border: 1px solid #e2edf7;
            transition: all 0.2s;
        }
        .grid-item strong {
            font-size: 18px;
            font-weight: 800;
            color: #0f3b5c;
            display: block;
            margin-bottom: 8px;
        }
        .grid-item span {
            font-size: 14px;
            font-weight: 500;
            color: #2c4c6e;
            line-height: 1.45;
        }
        .project-area {
            margin: 35px 0 15px;
        }
        .project-card {
            background: #ffffff;
            border: 1px solid #e0ecf9;
            border-radius: 20px;
            padding: 16px 20px;
            margin-bottom: 14px;
            box-shadow: 0 2px 6px rgba(0,0,0,0.03);
        }
        .project-title {
            font-size: 17px;
            font-weight: 800;
            color: #0a2540;
            margin-bottom: 6px;
            display: flex;
            align-items: center;
            gap: 6px;
        }
        .project-link {
            display: inline-block;
            margin-top: 10px;
            color: #1e6f9f;
            text-decoration: none;
            font-weight: 600;
            font-size: 13px;
            border-bottom: 1px dashed #8bb9da;
        }
        .project-link:hover {
            text-decoration: none;
            border-bottom: 1px solid #1e6f9f;
        }
        .badge {
            background-color: #eef2ff;
            border-radius: 30px;
            padding: 4px 14px;
            font-size: 12px;
            font-weight: 700;
            color: #1a5d8f;
        }
        .cta-button {
            background-color: #1a6a9e;
            color: #ffffff !important;
            text-decoration: none;
            padding: 14px 28px;
            border-radius: 48px;
            font-weight: 700;
            font-size: 16px;
            display: inline-block;
            transition: 0.2s;
            box-shadow: 0 6px 12px rgba(0, 53, 84, 0.15);
            margin: 8px 4px;
        }
        .cta-button-outline {
            background-color: transparent;
            border: 2px solid #1a6a9e;
            color: #1a6a9e !important;
            box-shadow: none;
            padding: 12px 26px;
            font-weight: 700;
        }
        .cta-button:hover {
            background-color: #0e4d72;
            transform: translateY(-2px);
        }
        .cta-button-outline:hover {
            background-color: #eaf4fc;
            transform: translateY(-2px);
        }
        .divider-light {
            height: 1px;
            background: #e2edf7;
            margin: 30px 0 20px;
        }
        .bold-highlight {
            font-weight: 800;
            color: #0a4b6e;
        }
        .footer {
            background-color: #f7fafd;
            padding: 28px 35px;
            text-align: center;
            border-top: 1px solid #e2edf7;
        }
        .footer p {
            font-size: 13px;
            color: #456e8c;
            margin: 6px 0;
            font-weight: 500;
        }
        .footer a {
            color: #1a6a9e;
            text-decoration: none;
            font-weight: 700;
        }
        @media only screen and (max-width: 480px) {
            .content, .footer { padding: 28px 20px; }
            .grid-item { flex: 1 1 100%; }
            h2 { font-size: 22px; }
            .stipend-amount { font-size: 28px; }
            .top-cta-bar { flex-direction: column; padding: 16px; }
            .top-cta-button { font-size: 16px; padding: 10px 24px; }
            .cta-button { padding: 12px 22px; font-size: 14px; }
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
                            <h1>APARAITECH SOFTWARE</h1>
                            <div class="tagline">Live Industry Project • Paid Student Internship</div>
                           </td>
                    </tr>
                    <tr>
                        <td class="content">
                            <div class="top-cta-bar">
                                <a href="https://forms.gle/kJZCBWBKmQZq3ifw6" class="top-cta-button">📝 Apply Now →</a>
                            </div>
                            <h2>🚀 Turn your skills into real impact</h2>
                            <p class="intro-text">Dear {{STUDENT_NAME}},</p>
                            <p class="intro-text"><strong class="bold-highlight">APARAITECH SOFTWARE</strong> invites passionate engineering/IT students to join our <strong class="bold-highlight">3‑month Live Industry Project Program</strong>. You won’t just learn — you’ll build, deploy, and contribute to production-grade software used by real clients.</p>
                            <div class="stipend-card">
                                <div class="stipend-amount">₹10,000 – ₹15,000 <span style="font-size: 18px;">/month</span></div>
                                <div class="stipend-label">💰 Monthly stipend (performance-based + project-linked)</div>
                                <p style="margin: 12px 0 0 0; font-size: 14px; font-weight: 600; color: #2c628b;">+ official offer letter, certificate of excellence & LinkedIn recommendation</p>
                            </div>
                            <div class="highlight-grid">
                                <div class="grid-item">
                                    <strong>⚡ Live client projects</strong>
                                    <span>Work on real dashboards, LMS, attendance systems, and APIs used by 1000+ users.</span>
                                </div>
                                <div class="grid-item">
                                    <strong>🎓 1:1 Industry mentorship</strong>
                                    <span>Senior engineers guide you through agile workflow, code reviews, and deployment.</span>
                                </div>
                                <div class="grid-item">
                                    <strong>🛠️ Full-stack exposure</strong>
                                    <span>MERN, Django, cloud (AWS/Azure), CI/CD, database design — end-to-end.</span>
                                </div>
                                <div class="grid-item">
                                    <strong>📜 Completion perks</strong>
                                    <span>Letter of recommendation, performance bonus, priority hiring for full‑time roles.</span>
                                </div>
                            </div>
                            <div class="project-area">
                                <div style="margin-bottom: 18px;">
                                    <span class="badge">🔨 YOU WILL WORK ON ACTIVE PRODUCTION SYSTEMS</span>
                                    <p style="margin-top: 10px; font-size: 14px; font-weight: 500; color: #2c4c6e;">As an intern, you’ll collaborate on real repositories, ship features, and fix issues for these live platforms:</p>
                                </div>
                                <div class="project-card">
                                    <div class="project-title">📘 LMS Platform for Institutes</div>
                                    <div>Course management, real-time quiz engine, role-based analytics.</div>
                                    <a href="http://lms.aparaitech.org" class="project-link" target="_blank">Explore live project →</a>
                                </div>
                                <div class="project-card">
                                    <div class="project-title">🪑 Interior Design Portfolio + Admin</div>
                                    <div>Dynamic portfolio with client inquiry dashboard & image CDN integration.</div>
                                    <a href="https://interior.aparaitech.org" class="project-link" target="_blank">View production site →</a>
                                </div>
                                <div class="project-card">
                                    <div class="project-title">👥 Employee Attendance System</div>
                                    <div>Face recognition + web check-in, real-time reports for enterprises.</div>
                                    <a href="https://empattendance.aparaitech.org" class="project-link" target="_blank">Check live demo →</a>
                                </div>
                                <div class="project-card">
                                    <div class="project-title">🎓 Alumni Network Portal (SVP College)</div>
                                    <div>Community platform for 5000+ alumni, event module, job board.</div>
                                    <a href="http://svpmalumni.aparaitech.org" class="project-link" target="_blank">Visit alumni portal →</a>
                                </div>
                                <div class="project-card">
                                    <div class="project-title">🧪 Automated Testing Suite</div>
                                    <div>QA automation platform used internally by 3 startup clients.</div>
                                    <a href="https://test.aparaitech.org" class="project-link" target="_blank">See test dashboard →</a>
                                </div>
                            </div>
                            <div class="divider-light"></div>
                            <div>
                                <div style="margin-bottom: 12px;"><strong class="bold-highlight">✅ Who can apply?</strong></div>
                                <ul style="padding-left: 20px; margin-top: 0; color: #1e3a5f; line-height: 1.5; font-weight: 500;">
                                    <li>Students pursuing <strong>B.E/B.Tech (CS/IT/ECE)</strong>, MCA, or related fields (2024, 2025, 2026 passing batch)</li>
                                    <li>Basic understanding of web technologies <strong>(JavaScript/Python/Java)</strong> and SQL</li>
                                    <li>Strong problem-solving & willingness to work in fast-paced environment</li>
                                    <li>Remote / hybrid (Pune based optional). Minimum <strong>20-25 hours/week</strong> flexible</li>
                                </ul>
                            </div>
                            <div style="margin: 28px 0 14px;">
                                <div><strong class="bold-highlight">📌 Selection process (transparent & merit-based)</strong></div>
                                <ul style="padding-left: 20px; color: #1e3a5f; font-weight: 500;">
                                    <li>Step 1: Resume & portfolio screening</li>
                                    <li>Step 2: Technical assessment (coding + logic) – online</li>
                                    <li>Step 3: Technical interview with project lead</li>
                                    <li>Step 4: Onboarding & live project assignment</li>
                                </ul>
                                <p style="font-size: 14px; background: #f0f7fe; padding: 14px; border-radius: 20px; margin: 18px 0 8px; font-weight: 600;">🚀 <strong class="bold-highlight">Why this internship?</strong> Real-world deliverables, exposure to version control (Git), Jira, CI/CD pipelines, and production debugging. <strong>Top performers get pre-placement offer (PPO)</strong> with industry salary.</p>
                            </div>
                            <div style="text-align: center; margin: 35px 0 20px;">
                                <a href="mailto:info@aparaitech@gmail.com?subject=Student%20Live%20Project%20Internship%20Application&body=Hello%20APARAITECH%20Team%2C%0A%0AI%20am%20interested%20in%20the%203-month%20industry%20project%20internship%20with%20stipend.%0A%0AMy%20name%3A%20%0ACollege%3A%20%0AYear%20of%20graduation%3A%20%0ATechnical%20skills%3A%20%0AAttaching%20my%20resume%20in%20next%20email%2Flink.%0A%0AThank%20you." class="cta-button">📧 Apply via Email (fast track)</a>
                                <a href="https://forms.gle/kJZCBWBKmQZq3ifw6" class="cta-button cta-button-outline">📝 Fill application form</a>
                                <p style="font-size: 12px; margin-top: 14px; font-weight: 500; color: #547a99;">Deadline: Rolling applications – next cohort starts from <strong>1st week of June 2026</strong>.<br>Limited seats <strong>(12 interns per batch)</strong>.</p>
                            </div>
                            <div class="divider-light"></div>
                            <p style="text-align: center; font-size: 14px; margin: 10px 0 5px; font-weight: 600;">📢 <strong class="bold-highlight">Program at a glance</strong> — Duration: 3 months | Stipend: ₹10k-₹15k/month | Mode: Remote (India) + Pune coworking access</p>
                        </td>
                    </tr>
                    <tr>
                        <td class="footer">
                            <p><strong>APARAITECH SOFTWARE</strong> — Where students become industry-ready engineers.</p>
                            <p>📍 Pune, India | 🌐 <a href="http://www.aparaitech.org">www.aparaitech.org</a></p>
                            <p>📞 +91 8261840199 | ✉️ <a href="mailto:info@aparaitech@gmail.com">info@aparaitech@gmail.com</a></p>
                            <p style="font-size: 12px; margin-top: 14px;">For queries, reach out with subject “Internship inquiry”. We believe in equal opportunity and merit-driven selection.</p>
                            <p style="font-size: 11px; color: #6c8eaa;">If you no longer wish to receive opportunities, <a href="#">click here</a> (we never spam).</p>
                        </td>
                    </tr>
                </table>
                <p style="text-align: center; font-size: 11px; color: #6b8cae; margin-top: 24px;">© 2026 APARAITECH — Empowering student talent with live industry projects</p>
            </td>
        </table>
    </table>
</body>
</html>"""

# -------------------------------------------------

def clean_column_names(df):
    df.columns = df.columns.str.replace('\n', '').str.strip()
    return df

def get_recipients_from_csv(csv_url):
    """Returns list of tuples (name, email)"""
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

    # Replace the correct placeholder {{STUDENT_NAME}}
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