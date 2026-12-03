from uuid import uuid4
from sqlalchemy import select
from aeroguard.database import SessionLocal, FrameRecord, EventRecord, AlertRecord, init_db
from aeroguard.processor import build_observation
from aeroguard.alerts import evaluate_alerts
from aeroguard.simulator import demo_data

def reset_and_seed():
    init_db()
    frames, telemetry = demo_data()
    observations = [build_observation(f, t) for f, t in zip(frames, telemetry)]
    alerts = evaluate_alerts(observations)
    with SessionLocal() as db:
        db.query(AlertRecord).delete()
        db.query(EventRecord).delete()
        db.query(FrameRecord).delete()
        for obs in observations:
            t = obs.telemetry
            db.add(FrameRecord(
                frame_id=obs.frame_id, timestamp=obs.timestamp,
                description=obs.description, zone=obs.zone,
                objects=",".join(obs.objects), activities=",".join(obs.activities),
                drone_id=t.drone_id if t else "UNKNOWN",
                latitude=t.latitude if t else 0, longitude=t.longitude if t else 0,
                altitude_m=t.altitude_m if t else 0
            ))
            for activity in (obs.activities or ["observation"]):
                db.add(EventRecord(
                    event_id=str(uuid4())[:10], timestamp=obs.timestamp,
                    frame_id=obs.frame_id, event_type=activity,
                    description=obs.description, zone=obs.zone,
                    objects=",".join(obs.objects)
                ))
        for alert in alerts:
            record = dict(alert)
            record["related_frame_ids"] = ",".join(record.get("related_frame_ids", []))
            db.add(AlertRecord(**record))
        db.commit()
    return len(observations), len(alerts)

def get_data():
    init_db()
    with SessionLocal() as db:
        frames = db.scalars(select(FrameRecord).order_by(FrameRecord.timestamp)).all()
        events = db.scalars(select(EventRecord).order_by(EventRecord.timestamp)).all()
        alerts = db.scalars(select(AlertRecord).order_by(AlertRecord.timestamp.desc())).all()
        for alert in alerts:
            if isinstance(alert.related_frame_ids, str):
                alert.related_frame_ids = alert.related_frame_ids.split(",") if alert.related_frame_ids else []
        return frames, events, alerts

def acknowledge_alert(alert_id):
    with SessionLocal() as db:
        item = db.get(AlertRecord, alert_id)
        if item:
            item.acknowledged = True
            db.commit()

def search_frames(query="", object_filter="All", zone_filter="All"):
    frames, _, _ = get_data()
    q = query.lower().strip()
    result = []
    for frame in frames:
        if object_filter != "All" and object_filter.lower() not in frame.objects.lower():
            continue
        if zone_filter != "All" and zone_filter.lower() not in frame.zone.lower():
            continue
        haystack = f"{frame.frame_id} {frame.timestamp.isoformat()} {frame.description} {frame.objects} {frame.activities} {frame.zone}".lower()
        if q and q not in haystack:
            continue
        result.append(frame)
    return result
