from datetime import datetime
from django.utils import timezone
from django.shortcuts import render
from core.db import db
from core.utils import current_user, login_required
from bson.decimal128 import Decimal128

@login_required
def monthly_report(request):
    user = current_user(request)
    now = timezone.localtime()
    year = int(request.GET.get("year", now.year))
    month = int(request.GET.get("month", now.month))
    start = datetime(year, month, 1)
    end = datetime(year + (month == 12), 1 if month == 12 else month + 1, 1)
    rows = list(db.transactions.aggregate([
        {"$match": {"user_id": user["_id"], "transaction_date": {"$gte": start, "$lt": end}}},
        {"$group": {"_id": {"type": "$transaction_type", "category": "$category"}, "total": {"$sum": "$amount"}}},
        {"$sort": {"_id.category": 1}},
    ]))
    labels, values, kinds = [], [], []
    for row in rows:
        total = row["total"]
        if isinstance(total, Decimal128):
            total = total.to_decimal()
        labels.append(row["_id"]["category"])
        values.append(float(total))
        kinds.append(row["_id"]["type"])
    return render(request, "reports/monthly.html", {
        "year": year, "month": month, "labels": labels, "values": values, "kinds": kinds,
    })
