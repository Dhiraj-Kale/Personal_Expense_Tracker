from datetime import datetime
from decimal import Decimal, InvalidOperation
from bson.decimal128 import Decimal128
from django.shortcuts import render, redirect
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from core.db import db
from core.utils import current_user, login_required

@login_required
@require_http_methods(["GET", "POST"])
def budget_list(request):
    user = current_user(request)
    categories = list(db.categories.find({"type": "expense"}).sort("name", 1))
    if request.method == "POST":
        try:
            category = request.POST.get("category")
            amount = Decimal(request.POST.get("amount", ""))
            month = request.POST.get("month", "")
            datetime.strptime(month + "-01", "%Y-%m-%d")
            if amount <= 0 or not amount.is_finite() or not db.categories.find_one({"name": category, "type": "expense"}):
                raise ValueError
            year, mon = map(int, month.split("-"))
            db.budgets.update_one(
                {"user_id": user["_id"], "category": category, "year": year, "month": mon},
                {"$set": {"amount": Decimal128(amount), "updated_at": datetime.utcnow()},
                 "$setOnInsert": {"user_id": user["_id"], "category": category, "year": year, "month": mon}},
                upsert=True,
            )
            messages.success(request, "Budget saved.")
            return redirect("budgets:list")
        except (InvalidOperation, ValueError, TypeError):
            messages.error(request, "Please enter a valid category, month and positive amount.")
    budgets = list(db.budgets.find({"user_id": user["_id"]}).sort([("year", -1), ("month", -1)]))
    return render(request, "budgets/list.html", {"categories": categories, "budgets": budgets})
