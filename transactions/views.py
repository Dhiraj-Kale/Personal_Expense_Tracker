
from django.shortcuts import render

from core.db import db


def transaction_form(request):
    categories = list(
        db["categories"].find({}).sort("name", 1)
    )

    context = {
        "categories": categories,
    }

    return render(
        request,
        "transactions/transaction_form.html",
        context,
    )
