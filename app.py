import os
from flask import Flask, jsonify, request, render_template, Response
import pandas as pd
from src.expense_manager import ExpenseManager
from src.budget_reporter import BudgetReporter

app = Flask(__name__)
DATA_PATH = os.environ.get("EXPENSE_DATA_PATH", "data/expenses.csv")
manager = ExpenseManager(DATA_PATH)
reporter = BudgetReporter(DATA_PATH)

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/health")
def health():
    return jsonify(status="ok")

@app.get("/api/expenses")
def expenses():
    df = manager.filter_expenses()
    if df.empty:
        return jsonify([])
    return jsonify(df.fillna("").to_dict(orient="records"))

@app.post("/api/expenses")
def add_expense():
    payload = request.get_json(silent=True) or {}
    try:
        tags = payload.get("tags", "")
        if isinstance(tags, str):
            tags = [t.strip() for t in tags.split(",") if t.strip()]
        item = manager.add_expense(
            title=payload.get("title", ""),
            amount=payload.get("amount", ""),
            category=payload.get("category", ""),
            tags=tags,
            date=payload.get("date") or None
        )
        return jsonify(item), 201
    except (ValueError, TypeError) as exc:
        return jsonify(error=str(exc)), 400

@app.get("/api/summary")
def summary():
    month = request.args.get("month")
    if not month:
        month = pd.Timestamp.today().strftime("%Y-%m")
    report = reporter.generate_monthly_summary(month)
    return jsonify(report)

@app.get("/api/export")
def export_csv():
    df = manager.filter_expenses()
    csv_data = df.to_csv(index=False)
    return Response(csv_data, mimetype="text/csv",
                    headers={"Content-Disposition": "attachment; filename=expenses.csv"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
