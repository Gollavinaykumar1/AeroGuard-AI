from sqlalchemy import create_engine,String,Float,DateTime,Text,Boolean,ForeignKey
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column,sessionmaker
from aeroguard.config import DATABASE_URL
connect_args={"check_same_thread":False} if DATABASE_URL.startswith("sqlite") else {}
engine=create_engine(DATABASE_URL,connect_args=connect_args,future=True)
SessionLocal=sessionmaker(bind=engine,autoflush=False,autocommit=False)
class Base(DeclarativeBase): pass
class FrameRecord(Base):
 __tablename__="frames"
 frame_id:Mapped[str]=mapped_column(String,primary_key=True)
 timestamp:Mapped[object]=mapped_column(DateTime,index=True)
 description:Mapped[str]=mapped_column(Text)
 zone:Mapped[str]=mapped_column(String,index=True)
 objects:Mapped[str]=mapped_column(Text,default="")
 activities:Mapped[str]=mapped_column(Text,default="")
 drone_id:Mapped[str]=mapped_column(String,default="DRONE-01")
 latitude:Mapped[float]=mapped_column(Float,default=0.0)
 longitude:Mapped[float]=mapped_column(Float,default=0.0)
 altitude_m:Mapped[float]=mapped_column(Float,default=0.0)
class EventRecord(Base):
 __tablename__="events"
 event_id:Mapped[str]=mapped_column(String,primary_key=True)
 timestamp:Mapped[object]=mapped_column(DateTime,index=True)
 frame_id:Mapped[str]=mapped_column(ForeignKey("frames.frame_id"))
 event_type:Mapped[str]=mapped_column(String,index=True)
 description:Mapped[str]=mapped_column(Text)
 zone:Mapped[str]=mapped_column(String,index=True)
 objects:Mapped[str]=mapped_column(Text,default="")
class AlertRecord(Base):
 __tablename__="alerts"
 alert_id:Mapped[str]=mapped_column(String,primary_key=True)
 timestamp:Mapped[object]=mapped_column(DateTime,index=True)
 severity:Mapped[str]=mapped_column(String,index=True)
 location:Mapped[str]=mapped_column(String)
 description:Mapped[str]=mapped_column(Text)
 reason:Mapped[str]=mapped_column(Text)
 recommended_action:Mapped[str]=mapped_column(Text)
 related_frame_ids:Mapped[str]=mapped_column(Text)
 acknowledged:Mapped[bool]=mapped_column(Boolean,default=False)
def init_db(): Base.metadata.create_all(bind=engine)
