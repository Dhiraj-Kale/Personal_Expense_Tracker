from datetime import datetime
from decimal import Decimal, InvalidOperation
from bson import ObjectId
from bson.decimal128 import Decimal128
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from core.db import db
from core.utils import current_user, login_required

def _categories():
    return list(db.categories.find({}).sort("name", 1))

@login_required
def transaction_list(request):
    user = current_user(request)
    items = list(db.transactions.find({"user_id": user["_id"]}).sort("transaction_date", -1))
    for item in items:
        item["id"] = str(item["_id"])
    return render(request, "transactions/list.html", {"transactions": items})

@login_required
@require_http_methods(["GET", "POST"])
def transaction_form(request, transaction_id=None):
    user = current_user(request)
    try:
        object_id = ObjectId(transaction_id) if transaction_id else None
    except Exception:
        object_id = None
    existing = db.transactions.find_one({"_id": object_id, "user_id": user["_id"]}) if object_id else None
    if transaction_id and not existing:
        messages.error(request, "Transaction not found.")
        return redirect("transactions:list")
    if request.method == "POST":
        kind = request.POST.get("transaction_type")
        category = request.POST.get("category")
        description = request.POST.get("description", "").strip()
        try:
            amount = Decimal(request.POST.get("amount", ""))
            date = datetime.strptime(request.POST.get("transaction_date", ""), "%Y-%m-%d")
            if kind not in ("income", "expense") or not amount.is_finite() or amount <= 0:
                raise ValueError
            if not db.categories.find_one({"name": category}):
                raise ValueError
            doc = {
                "user_id": user["_id"], "transaction_type": kind,
                "amount": Decimal128(amount), "category": category,
                "description": description, "transaction_date": date,
                "created_at": datetime.utcnow(),
            }
            if existing:
                doc.pop("created_at")
                db.transactions.update_one({"_id": existing["_id"], "user_id": user["_id"]}, {"$set": doc})
                messages.success(request, "Transaction updated successfully.")
            else:
                db.transactions.insert_one(doc)
                messages.success(request, "Transaction saved successfully.")
            return redirect("transactions:list")
        except (InvalidOperation, ValueError, TypeError):
            messages.error(request, "Please enter a valid type, positive amount, category and date.")
    return render(request, "transactions/form.html", {"categories": _categories(), "item": existing})

@login_required
def delete_transaction(request, transaction_id):
    user = current_user(request)
    if request.method == "POST":
        try:
            object_id = ObjectId(transaction_id)
            db.transactions.delete_one({"_id": object_id, "user_id": user["_id"]})
        except Exception:
            messages.error(request, "Invalid transaction.")
        messages.success(request, "Transaction deleted.")
    return redirect("transactions:list")
