
import os

from pymongo import MongoClient

MONGO_URI = os.getenv(
    "MONGO_URI",
    "mongodb://localhost:27017"
)

MONGO_DB_NAME = "personal_expense_tracker"

client = MongoClient(
    MONGO_URI,
    serverSelectionTimeoutMS=5000,
)

db = client[MONGO_DB_NAME]
