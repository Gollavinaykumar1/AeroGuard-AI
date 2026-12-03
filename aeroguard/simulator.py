from datetime import datetime
from aeroguard.schemas import FrameInput,Telemetry
def demo_data():
 raw=[
 ("F001","2026-12-03T21:55:00","A blue Ford F150 enters through the main gate.","MAIN_GATE",34.0),
 ("F002","2026-12-03T21:57:00","A person wearing a black jacket walks near the main gate.","MAIN_GATE",34.5),
 ("F003","2026-12-03T22:01:00","The blue Ford F150 is parked near the garage.","GARAGE",35.0),
 ("F004","2026-12-03T22:04:00","A person in a black jacket is still observed near the main gate.","MAIN_GATE",35.0),
 ("F005","2026-12-03T22:07:00","A person remains near the main gate; no clear entry or exit is visible.","MAIN_GATE",36.0),
 ("F006","2026-12-03T23:48:00","A white van enters the restricted storage zone.","RESTRICTED_STORAGE",42.0),
 ("F007","2026-12-04T00:12:00","A person is observed near the perimeter fence.","PERIMETER",125.0)]
 frames=[]; telemetry=[]
 for fid,ts,desc,zone,alt in raw:
  dt=datetime.fromisoformat(ts); frames.append(FrameInput(frame_id=fid,timestamp=dt,description=desc,zone=zone))
  telemetry.append(Telemetry(timestamp=dt,drone_id="DRONE-01",latitude=12.9716+len(frames)*0.0001,longitude=77.5946+len(frames)*0.0001,altitude_m=alt,speed_mps=2.1,zone=zone))
 return frames,telemetry
