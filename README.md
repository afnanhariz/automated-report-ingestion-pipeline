# Automated Email & OCR Report Ingestion Pipeline

A Python automation workflow built to eliminate repetitive manual handling of recurring daily email reports—automatically connecting to an inbox via IMAP, downloading attachments, standardizing filenames, and inspecting report content with OCR[cite: 17].

## Problem Solved
Manually checking recurring emails, downloading attachments, renaming files consistently, and inspecting visual report pages or charts is time-consuming and prone to human error or skipped files[cite: 17].

## How It Works
1. **Email Retrieval (`auto_download.py`):** Connects securely over IMAP (`imaplib`), filters messages by sender and target/current date, and saves attachments into a structured output directory[cite: 17].
2. **Filename Sanitization:** Cleans invalid characters and extra whitespace so saved files stay organized and collision-free[cite: 17].
3. **Report Verification & Processing (`check_graphs.py`):** Processes report outputs/visuals to support faster anomaly spotting and reporting workflows[cite: 17].

## Tech Stack
* **Language:** Python 3
* **Standard & External Libraries:** `imaplib`, `email`, `os`, `re`, `datetime`, OCR/image & data utilities

## Setup & Usage
1. Clone the repository and create/activate a virtual environment.
2. Set your configuration values or environment variables (`EMAIL_ACCOUNT`, `APP_PASSWORD`, `SAVE_FOLDER`, `SENDER_EMAIL`)[cite: 17]—never commit real credentials or confidential company data.
3. Run the script:
   ```bash
   python auto_download.py
