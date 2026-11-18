from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages
from core.db import db
from bson import ObjectId

def current_user(request):
    user_id = request.session.get("user_id")
    if not user_id:
        return None
    try:
        return db.users.find_one({"_id": ObjectId(user_id), "is_active": True})
    except Exception:
        return None

def login_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not current_user(request):
            messages.info(request, "Please log in to continue.")
            return redirect("accounts:login")
        return view_func(request, *args, **kwargs)
    return wrapper
