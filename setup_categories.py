
from core.db import db, client

categories = [
    {"name": "Food", "type": "expense"},
    {"name": "Transport", "type": "expense"},
    {"name": "Shopping", "type": "expense"},
    {"name": "Bills", "type": "expense"},
    {"name": "Health", "type": "expense"},
    {"name": "Education", "type": "expense"},
    {"name": "Salary", "type": "income"},
    {"name": "Freelancing", "type": "income"},
    {"name": "Business", "type": "income"},
    {"name": "Other Income", "type": "income"},
]

collection = db["categories"]

for category in categories:
    collection.update_one(
        {"name": category["name"], "type": category["type"]},
        {"$setOnInsert": category},
        upsert=True,
    )

print("Categories setup completed!")
print("Total categories:", collection.count_documents({}))

client.close()
