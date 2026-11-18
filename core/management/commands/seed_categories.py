from django.core.management.base import BaseCommand
from core.db import db

CATEGORIES = [
    ("Food", "expense"), ("Transport", "expense"), ("Shopping", "expense"),
    ("Bills", "expense"), ("Health", "expense"), ("Education", "expense"),
    ("Salary", "income"), ("Freelancing", "income"), ("Business", "income"),
    ("Other Income", "income"),
]

class Command(BaseCommand):
    help = "Insert or update the default income and expense categories."

    def handle(self, *args, **options):
        for name, kind in CATEGORIES:
            db.categories.update_one(
                {"name": name},
                {"$set": {"name": name, "type": kind}},
                upsert=True,
            )
        self.stdout.write(self.style.SUCCESS(
            f"Categories setup completed! Total categories: {db.categories.count_documents({})}"
        ))
