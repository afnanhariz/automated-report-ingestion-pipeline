import imaplib
import email
import os
import re
from email.header import decode_header
from datetime import datetime

# --- CONFIGURATION ---
EMAIL_ACCOUNT = "YOUR_EMAIL"
APP_PASSWORD = "YOUR_PASSWORD"      # <---  App Password (spaces removed)
SAVE_FOLDER = r"YOUR_FOLDER"
SENDER_EMAIL = "YOUR_SENDER_EMAIL"           # The script will look for this sender

# --- DATE FILTERING ---
# Leave this blank "" to automatically download TODAY's emails.
# OR type a specific date in IMAP format (e.g., "04-Jul-2024") to get past emails.
TARGET_DATE = "2-SEP-2026" 

def clean_filename(subject):
    # Replace hidden "Enter" keys and Tabs with a normal space
    subject = re.sub(r'[\r\n\t]', ' ', subject)
    # Remove illegal Windows characters
    subject = re.sub(r'[\\/*?:"<>|]', "", subject)
    # Remove any extra spaces
    return " ".join(subject.split())

def download_ngoss_reports():
    print("Connecting to Gmail securely...")
    
    try:
        # Use Port 993 to help bypass some basic firewalls
        mail = imaplib.IMAP4_SSL("imap.gmail.com", 993)
        mail.login(EMAIL_ACCOUNT, APP_PASSWORD)
        mail.select("inbox")
        
        # Determine which date to search for
        if TARGET_DATE == "":
            # Automatically get today's date in IMAP format (e.g., 05-Jul-2024)
            search_date = datetime.now().strftime("%d-%b-%Y")
        else:
            search_date = TARGET_DATE
            
        print(f"Searching for reports from {SENDER_EMAIL} ON {search_date}...")
        
        # Search criteria: Emails from ngoss_admin ON the specific date
        search_criteria = f'(FROM "{SENDER_EMAIL}" ON "{search_date}")'
        status, messages = mail.search(None, search_criteria)
        
        email_ids = messages[0].split()
        if not email_ids:
            print(f"No reports found for {search_date}! You are all caught up.")
            return

        print(f"Found {len(email_ids)} emails for {search_date}. Downloading PDFs...")

        for e_id in email_ids:
            res, msg_data = mail.fetch(e_id, '(RFC822)')
            for response_part in msg_data:
                if isinstance(response_part, tuple):
                    msg = email.message_from_bytes(response_part[1])
                    
                    subject, encoding = decode_header(msg["Subject"])[0]
                    if isinstance(subject, bytes):
                        subject = subject.decode(encoding if encoding else 'utf-8')
                        
                    clean_subj = clean_filename(subject)
                    
                    for part in msg.walk():
                        if part.get_content_maintype() == 'multipart':
                            continue
                        if part.get('Content-Disposition') is None:
                            continue
                            
                        filename = part.get_filename()
                        if filename and filename.lower().endswith('.pdf'):
                            base_filename = clean_subj
                            new_filename = f"{base_filename}.pdf"
                            filepath = os.path.join(SAVE_FOLDER, new_filename)
                            
                            # Check for duplicates and add (1), (2), etc.
                            counter = 1
                            while os.path.exists(filepath):
                                new_filename = f"{base_filename} ({counter}).pdf"
                                filepath = os.path.join(SAVE_FOLDER, new_filename)
                                counter += 1
                            
                            # Save the file safely
                            with open(filepath, "wb") as f:
                                f.write(part.get_payload(decode=True))
                                
                            print(f"✅ Downloaded: {new_filename}")

        mail.close()
        mail.logout()
        print("Finished downloading!")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    download_ngoss_reports()