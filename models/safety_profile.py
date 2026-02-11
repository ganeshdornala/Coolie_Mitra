from datetime import datetime
def create_default_profile(worker_id):
    return{
        "worker_id":worker_id,
        "total_sessions": 0,
        "avg_safety_score": 0.0,
        "violation_count": 0,
        "risk_index": 0.0,
        "last_updated": datetime.utcnow()
    }