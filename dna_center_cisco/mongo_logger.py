from pymongo import MongoClient
from datetime import datetime


MONGO_HOST = "172.31.73.23"
MONGO_PORT = 27017
DB_NAME = "dnac_logs_db"
COLLECTION_NAME = "interactions"


client = MongoClient(f"mongodb://{MONGO_HOST}:{MONGO_PORT}/")
db = client[DB_NAME]
collection = db[COLLECTION_NAME]


def log_action(action, device_ip=None, success=True, details=None):
    doc = {
        "timestamp": datetime.utcnow(),
        "action": action,
        "device_ip": device_ip,
        "success": success,
        "details": details,
    }
    collection.insert_one(doc)
