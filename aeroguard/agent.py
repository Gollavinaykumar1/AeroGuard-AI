from collections import Counter
from aeroguard.config import GROQ_API_KEY,GROQ_MODEL
def correlate_events(observations):
 sightings=Counter()
 for obs in observations:
  for obj in obs.objects:
   if obj in {"truck","car","van","person"}: sightings[obj]+=1
 return {"sighting_counts":dict(sightings),"note":"Counts represent frame-level observations, not guaranteed unique physical identities."}
def deterministic_summary(observations,alerts):
 if not observations: return "No frames have been processed."
 counts=Counter(obj for o in observations for obj in o.objects if not obj.startswith("color:"))
 top=", ".join(f"{k}: {v} frame observation(s)" for k,v in counts.most_common(4)) or "no recognized objects"
 return f"The simulated sequence contains {len(observations)} indexed frames with {top}; {len(alerts)} rule-based alert(s) were generated for review."
def ask_from_records(question,frame_records,event_records,alert_records):
 q=question.lower()
 if not frame_records: return "There are no indexed observations yet. Run the simulation first."
 matches=[]
 for f in frame_records:
  hay=f"{f.description} {f.objects} {f.activities} {f.zone}".lower()
  if any(x in q for x in ["truck","vehicle","car","van"]) and any(x in hay for x in ["truck","vehicle","car","van"]): matches.append(f)
  elif "person" in q and "person" in hay: matches.append(f)
  elif any(x in q for x in ["night","midnight"]) and (f.timestamp.hour>=22 or f.timestamp.hour<5): matches.append(f)
  elif any(x in q for x in ["gate","garage","perimeter","restricted"]) and any(x in q for x in f.zone.lower()): matches.append(f)
 if "alert" in q or "suspicious" in q:
  if alert_records: return "\n".join(f"{a.severity}: {a.description} ({a.timestamp:%Y-%m-%d %H:%M}, {a.location}) — {a.reason}" for a in alert_records)
 if matches: return "\n".join(f"{f.frame_id} | {f.timestamp:%Y-%m-%d %H:%M} | {f.zone} | {f.description}" for f in matches[:12])
 return "I could not find matching evidence in the indexed frames. Try asking about trucks, people, nighttime activity, alerts, the gate or the garage."
def groq_summary(observations,fallback):
 if not GROQ_API_KEY: return fallback
 try:
  from groq import Groq
  client=Groq(api_key=GROQ_API_KEY)
  evidence="\n".join(f"{o.timestamp.isoformat()} | {o.zone} | {o.description}" for o in observations)
  response=client.chat.completions.create(model=GROQ_MODEL,messages=[{"role":"system","content":"Summarize only the supplied simulated drone observations in one cautious sentence. Do not invent facts or claim real-world detection."},{"role":"user","content":evidence}],temperature=0.1,max_tokens=120)
  return response.choices[0].message.content.strip()
 except Exception: return fallback
def ask_with_groq(question,frame_records,event_records,alert_records):
 fallback=ask_from_records(question,frame_records,event_records,alert_records)
 if not GROQ_API_KEY: return fallback
 try:
  from groq import Groq
  client=Groq(api_key=GROQ_API_KEY)
  evidence={"frames":[{"frame_id":f.frame_id,"timestamp":f.timestamp.isoformat(),"zone":f.zone,"description":f.description,"objects":f.objects,"activities":f.activities} for f in frame_records],"alerts":[{"severity":a.severity,"timestamp":a.timestamp.isoformat(),"location":a.location,"description":a.description,"reason":a.reason,"frames":a.related_frame_ids} for a in alert_records]}
  response=client.chat.completions.create(model=GROQ_MODEL,messages=[{"role":"system","content":"Answer only from supplied database evidence. Do not invent detections, identities, times or events. Distinguish frame-level sightings from confirmed unique objects."},{"role":"user","content":f"Question: {question}\nDatabase evidence: {evidence}"}],temperature=0.1,max_tokens=350)
  return response.choices[0].message.content.strip() or fallback
 except Exception: return fallback
