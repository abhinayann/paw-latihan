from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import engine
from app.models import Matkul

KODE = "IF25-22099"

# Soal 2.3: tambah satu mata kuliah; bila sudah ada, tampilkan bahwa data masih tersimpan
with Session(engine) as db:
    ada = db.scalar(select(Matkul).where(Matkul.kode == KODE))
    if ada:
        print(f"{KODE} sudah ada di basis data: {ada.nama}")
    else:
        db.add(Matkul(kode=KODE, nama="Pemrograman Web Lanjut", sks=3))
        db.commit()
        print(f"{KODE} berhasil ditambahkan")