
from django.shortcuts import render

from core.db import db


def home(request):
    categories_count = db["categories"].count_documents({})

    context = {
        "categories_count": categories_count,
    }

    return render(request, "core/home.html", context)


def categories(request):
    categories_list = list(
        db["categories"].find({}).sort("name", 1)
    )

    context = {
        "categories": categories_list,
    }

    return render(request, "core/categories.html", context)
