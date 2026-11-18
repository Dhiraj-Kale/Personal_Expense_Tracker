from django.shortcuts import render
from django.utils import timezone
from datetime import datetime
from bson.decimal128 import Decimal128
from core.db import db
from core.utils import current_user

def home(request):
    user = current_user(request)
    if not user:
        return render(request, "core/landing.html")
    now = timezone.localtime()
    start = datetime(now.year, now.month, 1)
    match = {"user_id": user["_id"], "transaction_date": {"$gte": start}}
    income = list(db.transactions.aggregate([
        {"$match": {**match, "transaction_type": "income"}},
        {"$group": {"_id": None, "total": {"$sum": "$amount"}}}
    ]))
    expense = list(db.transactions.aggregate([
        {"$match": {**match, "transaction_type": "expense"}},
        {"$group": {"_id": None, "total": {"$sum": "$amount"}}}
    ]))
    def amount(rows):
        value = rows[0]["total"] if rows else 0
        return float(value.to_decimal() if isinstance(value, Decimal128) else value)
    recent = list(db.transactions.find({"user_id": user["_id"]}).sort("created_at", -1).limit(5))
    return render(request, "core/dashboard.html", {
        "income": amount(income), "expense": amount(expense),
        "balance": amount(income) - amount(expense), "recent": recent,
    })
