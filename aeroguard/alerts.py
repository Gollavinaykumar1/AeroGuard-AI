from uuid import uuid4
from aeroguard.config import DEFAULT_ALTITUDE_MAX_M,LOITERING_MINUTES,NIGHT_START_HOUR,NIGHT_END_HOUR
def is_night(dt): return dt.hour>=NIGHT_START_HOUR or dt.hour<NIGHT_END_HOUR
def _alert(obs,severity,description,reason,action,related=None):
 return {"alert_id":str(uuid4())[:8],"timestamp":obs.timestamp,"severity":severity,"location":obs.zone,"description":description,"reason":reason,"recommended_action":action,"related_frame_ids":related or [obs.frame_id]}
def evaluate_alerts(observations,altitude_max=DEFAULT_ALTITUDE_MAX_M,loiter_minutes=LOITERING_MINUTES):
 alerts=[]
 for obs in observations:
  t=obs.telemetry
  if t and t.altitude_m>altitude_max: alerts.append(_alert(obs,"HIGH","Drone altitude exceeds configured operating threshold.",f"Observed altitude {t.altitude_m:.1f} m exceeds {altitude_max:.1f} m.","Review flight plan and return the drone to its approved altitude envelope."))
  if "vehicle" in obs.objects and "RESTRICTED" in obs.zone.upper(): alerts.append(_alert(obs,"HIGH","Vehicle observed in a restricted zone.",f"Vehicle observation is associated with zone {obs.zone}.","Verify authorization and inspect the relevant frame."))
  if "person" in obs.objects and is_night(obs.timestamp): alerts.append(_alert(obs,"MEDIUM","Person observed during nighttime monitoring.","A person was described in a frame during the configured nighttime window.","Review the frame and compare with authorized activity schedules."))
 people=[o for o in observations if "person" in o.objects]; by_zone={}
 for obs in people: by_zone.setdefault(obs.zone,[]).append(obs)
 for zone,group in by_zone.items():
  group.sort(key=lambda x:x.timestamp)
  if len(group)>=2:
   span=(group[-1].timestamp-group[0].timestamp).total_seconds()/60
   if span>=loiter_minutes:
    last=group[-1]; alerts.append(_alert(last,"HIGH",f"Potential person loitering near {zone.lower().replace('_',' ')}.",f"Person observations in {zone} span {span:.1f} minutes across {len(group)} frames.","Review the linked frames and verify whether the activity is authorized.",related=[o.frame_id for o in group]))
 return alerts
