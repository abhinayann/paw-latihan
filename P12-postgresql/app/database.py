import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session

load_dotenv()
engine = create_engine(os.environ["DATABASE_URL"])

class Base(DeclarativeBase):
    pass

# Soal 2.1: buka satu sesi basis data per request, lalu tutup otomatis
def get_db():
    with Session(engine) as db:
        yield db