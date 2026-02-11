from datetime import datetime
from database import db
from models.safety_profile import create_default_profile

profiles_collection = db["safety_profiles"]

def update_safety_profile(worker_id, session_score, violations_count):
    profile = profiles_collection.find_one({"worker_id": worker_id})

    if not profile:
        profile = create_default_profile(worker_id)

    total_sessions = profile["total_sessions"] + 1

    # Rolling average
    new_avg = (
        (profile["avg_safety_score"] * profile["total_sessions"]) + session_score
    ) / total_sessions

    new_violation_count = profile["violation_count"] + violations_count

    # Risk index (custom metric: higher = more risky)
    risk_index = max(0, 100 - new_avg + (new_violation_count * 2))

    profiles_collection.update_one(
        {"worker_id": worker_id},
        {"$set": {
            "worker_id": worker_id,
            "total_sessions": total_sessions,
            "avg_safety_score": round(new_avg, 2),
            "violation_count": new_violation_count,
            "risk_index": round(risk_index, 2),
            "last_updated": datetime.utcnow()
        }},
        upsert=True
    )
