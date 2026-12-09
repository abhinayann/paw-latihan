from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import engine
from app.models import Matkul

# Soal 2.2: cetak mata kuliah ber-SKS 3, urut nama
with Session(engine) as db:
    daftar = db.scalars(select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)).all()
    for m in daftar:
        print(m.kode, "|", m.nama, "|", m.sks, "SKS")