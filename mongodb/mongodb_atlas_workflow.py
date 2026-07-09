"""Atlas-ready MongoDB workflow for the MedLine resit assignment.

Set MONGODB_URI before running:
PowerShell: $env:MONGODB_URI="mongodb+srv://user:password@cluster-url/"
"""
from pathlib import Path
import json
import os
from pymongo import MongoClient, ASCENDING

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "medline_resit_dataset" / "patient_service_cases.jsonl"

client = MongoClient(os.environ["MONGODB_URI"])
db = client["medline_resit"]
collection = db["patient_service_cases"]

with DATA_PATH.open("r", encoding="utf-8") as handle:
    docs = [json.loads(line) for line in handle if line.strip()]

collection.delete_many({})
collection.insert_many(docs)

collection.create_index([("case_id", ASCENDING)], unique=True, name="idx_case_id_unique")
collection.create_index([("patient_id", ASCENDING)], name="idx_patient_id")
collection.create_index([("case_status", ASCENDING), ("priority", ASCENDING)], name="idx_status_priority")
collection.create_index([("opened_date", ASCENDING)], name="idx_opened_date")
collection.create_index([("events.event_type", ASCENDING)], name="idx_event_type")

query = {"case_status": "Open", "priority": "High"}
projection = {"_id": 0, "case_id": 1, "patient_id": 1, "case_type": 1, "priority": 1, "case_status": 1}
print("Documents:", collection.count_documents({}))
print("Open high-priority cases:", collection.count_documents(query))
print(collection.find(query, projection).explain()["queryPlanner"])
