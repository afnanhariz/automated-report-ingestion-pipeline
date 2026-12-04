# Automated Email & OCR Report Pipeline

A Python workflow designed to automate recurring daily report retrieval, filename sanitization, and visual report/graph inspection—reducing manual file handling, avoiding naming collisions, and flagging report anomalies faster.

## Overview
Handling recurring operational report emails manually—downloading attachments, renaming files consistently, and inspecting visual charts or status indicators—is time-consuming and prone to human error or missed files. This pipeline automates the retrieval and verification workflow using Python.

## Key Features
* **Automated Email Retrieval (`auto_download.py`):** Connects via IMAP (`imaplib`) and parses messages (`email`) filtered by sender and target/current date to download report attachments automatically.
* **Filename Sanitization & Organization:** Cleans control characters, invalid path symbols, and extra spacing from subjects/filenames so files stay organized and collision-free.
* **Visual Report & Graph Inspection (`check_graphs.py`):** Processes report pages/visuals (such as converting PDF pages to images and running OCR checks) to help spot missing data or status anomalies quickly.

## Project Structure
* `auto_download.py` — Connects to the mail server, filters emails by sender and date, sanitizes filenames, and saves attachments to the target directory.
* `check_graphs.py` — Inspects/processes report visuals and checks for status indicators or anomalies.

## Tech Stack
* **Language:** Python 3
* **Core Libraries & Tools:** `imaplib`, `email`, `os`, `re`, `datetime`, PDF-to-image / OCR utilities

## Setup & Configuration
1. Clone the repository and create/activate a virtual environment:
   ```bash
   git clone [https://github.com/afnanhariz/YOUR-AUTOMATION-REPO.git](https://github.com/afnanhariz/YOUR-AUTOMATION-REPO.git)
   cd YOUR-AUTOMATION-REPO
   python -m venv .venv
   # Windows (PowerShell):
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
