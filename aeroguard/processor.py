import re
from aeroguard.schemas import Observation
OBJECT_TERMS={"person":["person","man","woman","individual"],"truck":["truck","ford f150","pickup"],"car":["car","sedan"],"van":["van"],"vehicle":["vehicle","truck","car","van"]}
ACTIVITY_TERMS={"entry":["enters","enter","entered"],"loitering_candidate":["remains","still observed","loiter","stays"],"parked":["parked"],"restricted_zone_entry":["restricted","unauthorized"],"walking":["walks","walking"]}
def extract_terms(description:str):
 text=description.lower(); objects=[]
 for category,terms in OBJECT_TERMS.items():
  if any(term in text for term in terms): objects.append(category)
 activities=[name for name,terms in ACTIVITY_TERMS.items() if any(t in text for t in terms)]
 colors=re.findall(r"\b(blue|white|black|red|silver|gray|grey)\b",text)
 if colors: objects.extend([f"color:{c}" for c in sorted(set(colors))])
 return sorted(set(objects)),activities
def build_observation(frame,telemetry):
 objects,activities=extract_terms(frame.description)
 return Observation(frame_id=frame.frame_id,timestamp=frame.timestamp,description=frame.description,zone=frame.zone,objects=objects,activities=activities,telemetry=telemetry)
