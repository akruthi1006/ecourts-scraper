# eCourts Cause List Downloader — Internship Task

Goal: Real-time scraper + UI to fetch cause lists from eCourts and download per-judge PDFs for a given Court Complex and date.

Files:
 - scraper.py : Selenium-based scraper with CLI wrapper
 - app.py : Flask UI
 - templates/index.html, templates/result.html : minimal UI
 - requirements.txt

Prereqs:
 - Python 3.10+ recommended
 - Chrome browser installed
 - ChromeDriver is automatically downloaded by webdriver-manager

Install:
 1. python -m venv .venv
 2. source .venv/bin/activate   (or .venv\\Scripts\\activate on Windows)
 3. pip install -r requirements.txt

Run UI (demo):
 1. python app.py
 2. Open http://127.0.0.1:5000
 3. Fill State/District/Court Complex and date
 4. Click "Fetch & Download"
 5. After completion, download the ZIP from the result page

How to make demo video:
 - Show running `python app.py`
 - Open UI in browser, select "State: Delhi, District: New Delhi, Court Complex: Tis Hazari Courts", choose today's date
 - Click "Fetch & Download" and show PDFs in downloads folder and the JSON log
 - Mention that the system works in real time and uses Selenium to interact with the eCourts page

Submission:
 - Push repository to GitHub with this README
 - Record short demo video (phone screen or screen recorder)
 - Paste GitHub URL and video link into the provided form

Notes & Caveats:
 - The eCourts website HTML/JS may change; selectors are heuristic. If site layout changes, the selectors in scraper.py may need updating.
 - If the site blocks automated requests, consider adding short delays, more realistic user agent strings, or a small proxy/rotate approach (use responsibly).
 - For some courts the cause-list may only be accessible behind additional navigation — those require small selector tweaks.
