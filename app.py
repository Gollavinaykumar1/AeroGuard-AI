import streamlit as st
import pandas as pd
import plotly.express as px
from aeroguard.service import reset_and_seed,get_data,acknowledge_alert,search_frames
from aeroguard.agent import deterministic_summary,groq_summary,correlate_events,ask_with_groq
from aeroguard.database import init_db
st.set_page_config(page_title="AeroGuard AI | Drone Security Analyst",page_icon="🛰️",layout="wide")
st.markdown("""<style>.stApp{background:#08111f;color:#e8f0fa}[data-testid="stSidebar"]{background:#0d1b2c}.block-container{padding-top:1.5rem}h1,h2,h3{color:#edf6ff}</style>""",unsafe_allow_html=True)
init_db()
with st.sidebar:
 st.title("🛰️ AeroGuard AI"); st.caption("Agentic Drone Security Analyst")
 page=st.radio("Navigation",["Overview","Live Monitoring","Event Timeline","Security Alerts","Frame Explorer","AI Assistant","Architecture & Notes"])
 st.divider()
 if st.button("Load / Reset Demo Dataset",use_container_width=True):
  n,a=reset_and_seed(); st.success(f"Loaded {n} frames and {a} alerts.")
 st.caption("Input mode: simulated textual video + telemetry")
frames,events,alerts=get_data()
if not frames:
 reset_and_seed(); frames,events,alerts=get_data()
obs=[]
for f in frames:
 class O: pass
 o=O(); o.objects=f.objects.split(",") if f.objects else []; o.timestamp=f.timestamp; o.zone=f.zone; o.description=f.description
 obs.append(o)
summary=groq_summary(obs,deterministic_summary(obs,alerts))
st.title("AeroGuard AI")
st.caption("Property surveillance prototype · Simulated drone feed · Evidence-grounded event intelligence")
if page=="Overview":
 st.subheader("Operations overview"); c1,c2,c3,c4=st.columns(4)
 c1.metric("Frames indexed",len(frames)); c2.metric("Event records",len(events)); c3.metric("Active alerts",sum(not a.acknowledged for a in alerts)); c4.metric("Critical alerts",sum(a.severity=="CRITICAL" for a in alerts))
 st.info("Video summary: "+summary)
 left,right=st.columns([1.2,1])
 with left: st.subheader("Recent observations"); st.dataframe(pd.DataFrame([{"Time":f.timestamp.strftime("%H:%M:%S"),"Frame":f.frame_id,"Zone":f.zone,"Objects":f.objects,"Observation":f.description} for f in frames]),use_container_width=True,hide_index=True)
 with right:
  st.subheader("Object observation distribution"); counts={}
  for f in frames:
   for obj in f.objects.split(","):
    if obj and not obj.startswith("color:"): counts[obj]=counts.get(obj,0)+1
  if counts: st.plotly_chart(px.pie(names=list(counts),values=list(counts.values()),hole=.55),use_container_width=True)
  if alerts:
   sev={}
   for a in alerts: sev[a.severity]=sev.get(a.severity,0)+1
   st.subheader("Alert severity"); st.plotly_chart(px.bar(x=list(sev),y=list(sev.values()),labels={"x":"Severity","y":"Alerts"}),use_container_width=True)
elif page=="Live Monitoring":
 st.subheader("Simulated drone monitoring"); latest=frames[-1]; c1,c2,c3,c4=st.columns(4)
 c1.metric("Drone ID",latest.drone_id); c2.metric("Altitude",f"{latest.altitude_m:.1f} m"); c3.metric("Latitude",f"{latest.latitude:.5f}"); c4.metric("Longitude",f"{latest.longitude:.5f}")
 st.info("Simulated feed only. No physical drone or live camera is connected.")
 for f in reversed(frames):
  with st.container(border=True):
   st.write(f"**{f.frame_id} · {f.timestamp:%Y-%m-%d %H:%M:%S} · {f.zone}**"); st.write(f.description); st.caption(f"Objects: {f.objects or 'None'} | Activities: {f.activities or 'None'} | Altitude: {f.altitude_m:.1f} m")
elif page=="Event Timeline":
 st.subheader("Chronological event history"); st.dataframe(pd.DataFrame([{"Time":e.timestamp.strftime("%Y-%m-%d %H:%M:%S"),"Frame":e.frame_id,"Type":e.event_type,"Zone":e.zone,"Objects":e.objects,"Description":e.description} for e in events]),use_container_width=True,hide_index=True)
 st.subheader("Context across frames"); st.write("Sightings are frame-level observations, not guaranteed unique-object identity."); st.json(correlate_events(obs))
elif page=="Security Alerts":
 st.subheader("Security and safety alerts")
 if not alerts: st.success("No alerts currently recorded.")
 for a in alerts:
  with st.container(border=True):
   col1,col2=st.columns([4,1])
   with col1:
    st.markdown(f"**{a.severity} — {a.description}**"); st.caption(f"{a.timestamp:%Y-%m-%d %H:%M:%S} · {a.location} · Frames: {a.related_frame_ids}"); st.write("**Reason:**",a.reason); st.write("**Recommended action:**",a.recommended_action)
   with col2:
    st.write("Acknowledged" if a.acknowledged else "Pending")
    if not a.acknowledged and st.button("Acknowledge",key=a.alert_id): acknowledge_alert(a.alert_id); st.rerun()
elif page=="Frame Explorer":
 st.subheader("Searchable frame-by-frame index"); q=st.text_input("Search by object, description, timestamp or zone",placeholder="e.g. truck, gate, 22:04"); obj=st.selectbox("Object filter",["All","person","truck","car","van","vehicle"]); zone=st.selectbox("Location filter",["All"]+sorted({f.zone for f in frames})); results=search_frames(q,obj,zone); st.caption(f"{len(results)} matching frame(s)")
 st.dataframe(pd.DataFrame([{"Frame":f.frame_id,"Timestamp":f.timestamp.strftime("%Y-%m-%d %H:%M:%S"),"Zone":f.zone,"Objects":f.objects,"Activities":f.activities,"Description":f.description,"Altitude (m)":f.altitude_m} for f in results]),use_container_width=True,hide_index=True)
elif page=="AI Assistant":
 st.subheader("Ask questions about indexed observations"); st.caption("Answers are grounded in stored frame and alert records. Groq is optional."); question=st.text_input("Your question",placeholder="Show all truck events")
 if st.button("Ask agent",type="primary") and question: st.write(ask_with_groq(question,frames,events,alerts))
 st.markdown("**Try:** Show all truck events · What people were detected? · What suspicious alerts occurred? · What happened near the gate?")
elif page=="Architecture & Notes":
 st.subheader("Architecture"); st.code("Simulated frames ─┐\n                 ├─> Parser + telemetry join ─> SQLite index\nTelemetry ───────┘                         ├─> Rule-based alerts\n                                           ├─> Context summaries\n                                           └─> Streamlit dashboard + search")
 st.subheader("Engineering notes"); st.write("- Frame descriptions are simulated text, as permitted by the assignment."); st.write("- Alerts are deterministic rules; LLM output is not the sole emergency decision-maker."); st.write("- Repeated frame sightings do not prove unique identity."); st.write("- SQLite is suitable for this prototype; production scale requires durable managed storage and asynchronous ingestion.")
 st.success("Prototype scope is separated from future real-drone / real-video integration.")
