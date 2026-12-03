import os
from dotenv import load_dotenv
load_dotenv()
DATABASE_URL=os.getenv("DATABASE_URL","sqlite:///./aeroguard.db")
GROQ_API_KEY=os.getenv("GROQ_API_KEY","")
GROQ_MODEL=os.getenv("GROQ_MODEL","llama-3.3-70b-versatile")
DEFAULT_ALTITUDE_MAX_M=120.0
LOITERING_MINUTES=5
NIGHT_START_HOUR=22
NIGHT_END_HOUR=5
