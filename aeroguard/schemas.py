from datetime import datetime
from pydantic import BaseModel,Field
from typing import Optional
class Telemetry(BaseModel):
 timestamp:datetime
 drone_id:str="DRONE-01"
 latitude:float=Field(ge=-90,le=90)
 longitude:float=Field(ge=-180,le=180)
 altitude_m:float=Field(ge=0)
 speed_mps:float=Field(default=0,ge=0)
 zone:str
 flight_status:str="MONITORING"
class FrameInput(BaseModel):
 frame_id:str
 timestamp:datetime
 description:str
 zone:str
class Observation(BaseModel):
 frame_id:str
 timestamp:datetime
 description:str
 zone:str
 objects:list[str]=[]
 activities:list[str]=[]
 telemetry:Optional[Telemetry]=None
