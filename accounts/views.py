from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from django.views.decorators.http import require_http_methods
from core.db import db

@require_http_methods(["GET", "POST"])
def register(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")
        if not name or not email or len(password) < 8:
            messages.error(request, "Enter your name, a valid email and a password of at least 8 characters.")
        elif db.users.find_one({"email": email}):
            messages.error(request, "An account with this email already exists.")
        else:
            db.users.insert_one({
                "name": name, "email": email,
                "password": make_password(password),
                "is_active": True,
            })
            messages.success(request, "Account created. Please log in.")
            return redirect("accounts:login")
    return render(request, "accounts/register.html")

@require_http_methods(["GET", "POST"])
def login(request):
    if request.method == "POST":
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")
        user = db.users.find_one({"email": email, "is_active": True})
        if user and check_password(password, user["password"]):
            request.session.flush()
            request.session["user_id"] = str(user["_id"])
            request.session["user_name"] = user["name"]
            return redirect("core:home")
        messages.error(request, "Email or password is incorrect.")
    return render(request, "accounts/login.html")

def logout(request):
    request.session.flush()
    messages.success(request, "You have been logged out.")
    return redirect("accounts:login")
