# Expense Tracker System

A Python-based expense management application with a responsive web interface for recording transactions, organizing categories and tags, reviewing spending, and exporting expense data.

## Live Demo

**[Open Expense Tracker](https://expense-tracker-system-rnkd.onrender.com/)**

> Hosted on Render's free web-service plan. The service may spin down after inactivity, so the first request can take a little time. The free service filesystem is ephemeral: locally stored expense records can be lost when the service restarts or redeploys. Do not use this demo for sensitive or important financial records.

## Features

- Add expenses with title, amount, category, date, and custom tags.
- Validate amounts and dates before saving.
- View recorded transactions and total spending.
- Generate monthly spending summaries through the API.
- Filter expenses using the reusable Python expense manager.
- Export recorded transactions as CSV.
- Responsive interface for desktop and mobile browsers.

## Technology Stack

- Python 3.11
- Flask
- Pandas
- Gunicorn
- HTML, CSS, and JavaScript

## Run Locally

1. Clone the repository:

   ```bash
   git clone https://github.com/rajxy/Expense-Tracker-System.git
   cd Expense-Tracker-System
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   ```

   Windows:

   ```bash
   venv\\Scripts\\activate
   ```

   macOS/Linux:

   ```bash
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the web application:

   ```bash
   python app.py
   ```

5. Open http://127.0.0.1:5000 in your browser.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Expense tracker web interface |
| GET | `/health` | Service health check |
| GET | `/api/expenses` | List recorded expenses |
| POST | `/api/expenses` | Add an expense (JSON body) |
| GET | `/api/summary?month=YYYY-MM` | Monthly spending summary |
| GET | `/api/export` | Download expenses as CSV |

Example JSON for adding an expense:

```json
{
  "title": "Grocery shopping",
  "amount": 125.50,
  "category": "Food",
  "date": "2026-12-26",
  "tags": "weekly, supermarket"
}
```

## Render Deployment

This repository is configured for a free Render web service:

- Runtime: Python 3.11
- Build command: `pip install --no-cache-dir -r requirements.txt`
- Start command: `gunicorn --workers 1 --threads 2 --timeout 120 --bind 0.0.0.0:$PORT app:app`
- Health check: `/health`
- Database and paid persistent disk: not required for this demo.

## Project Structure

```text
Expense-Tracker-System/
├── app.py
├── main.py (Entry Point)
├── requirements.txt
├── .python-version
├── templates/
│   └── index.html
└── src/
    ├── budget_reporter.py
    ├── expense_manager.py
    ├── exporter.py
    └── validator.py
```

## Important Data Note

The current deployment stores transactions in a CSV file inside the Render service. Render's free web services do not provide persistent local storage, so data can be reset after restarts, redeployments, or instance replacement. A persistent production setup would need an external database or paid persistent storage. Avoid entering confidential financial information.

## Repository

[GitHub – Expense Tracker System](https://github.com/rajxy/Expense-Tracker-System)
