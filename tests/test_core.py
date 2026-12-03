from datetime import datetime,timedelta
from aeroguard.schemas import FrameInput,Telemetry
from aeroguard.processor import build_observation,extract_terms
from aeroguard.alerts import evaluate_alerts
def make_obs(fid,minute,description,zone="MAIN_GATE",altitude=30):
 dt=datetime(2026,12,3,23,0)+timedelta(minutes=minute); frame=FrameInput(frame_id=fid,timestamp=dt,description=description,zone=zone); telemetry=Telemetry(timestamp=dt,latitude=12.97,longitude=77.59,altitude_m=altitude,zone=zone); return build_observation(frame,telemetry)
def test_truck_extraction():
 objects,activities=extract_terms("A blue Ford F150 enters through the main gate."); assert "truck" in objects and "color:blue" in objects and "entry" in activities
def test_person_extraction():
 objects,_=extract_terms("A person walks near the entrance."); assert "person" in objects
def test_loitering_alert_after_threshold():
 alerts=evaluate_alerts([make_obs("F1",0,"A person is observed near the main gate."),make_obs("F2",6,"A person remains near the main gate.")],loiter_minutes=5); assert any("loitering" in a["description"].lower() for a in alerts)
def test_no_loitering_alert_below_threshold():
 alerts=evaluate_alerts([make_obs("F1",0,"A person is observed near the main gate."),make_obs("F2",2,"A person remains near the main gate.")],loiter_minutes=5); assert not any("loitering" in a["description"].lower() for a in alerts)
def test_altitude_alert():
 assert any("altitude" in a["description"].lower() for a in evaluate_alerts([make_obs("F1",0,"A person is near the fence.",altitude=130)],altitude_max=120))
def test_restricted_vehicle_alert():
 assert any("restricted" in a["description"].lower() for a in evaluate_alerts([make_obs("F1",0,"A white van enters the restricted storage zone.",zone="RESTRICTED_STORAGE")]))
def test_night_person_alert():
 assert any("nighttime" in a["description"].lower() for a in evaluate_alerts([make_obs("F1",0,"A person is observed near the perimeter.")]))
