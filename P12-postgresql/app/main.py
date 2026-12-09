from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Matkul

app = FastAPI(title="API KRS dengan PostgreSQL")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"], allow_methods=["*"], allow_headers=["*"])


class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$", examples=["IF25-22088"])
    nama: str = Field(min_length=3, examples=["Keamanan Aplikasi Web"])
    sks: int = Field(ge=1, le=6, examples=[3])
    deskripsi: str | None = None


class MatkulOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    kode: str
    nama: str
    sks: int
    deskripsi: str | None = None


def cari_atau_404(db: Session, kode: str) -> Matkul:
    matkul = db.scalar(select(Matkul).where(Matkul.kode == kode))
    if matkul is None:
        raise HTTPException(status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan")
    return matkul


@app.get("/")
def beranda():
    return {"pesan": "API KRS dengan PostgreSQL berjalan"}


# Soal 3.3: GET /matkul dari PostgreSQL
@app.get("/matkul", response_model=list[MatkulOut])
def daftar_matkul(sks: int | None = None, db: Session = Depends(get_db)):
    query = select(Matkul).order_by(Matkul.kode)
    if sks is not None:
        query = query.where(Matkul.sks == sks)
    return db.scalars(query).all()


# Soal 3.3: POST /matkul ke PostgreSQL, 409 bila kode sudah ada
@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah_matkul(data: MatkulIn, db: Session = Depends(get_db)):
    if db.scalar(select(Matkul).where(Matkul.kode == data.kode)):
        raise HTTPException(status_code=409, detail=f"Kode {data.kode} sudah ada")
    baru = Matkul(**data.model_dump())
    db.add(baru)
    db.commit()
    db.refresh(baru)
    return baru


# Pengayaan: PUT /matkul/{kode}, 404 bila tidak ada
@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, data: MatkulIn, db: Session = Depends(get_db)):
    matkul = cari_atau_404(db, kode)
    matkul.nama = data.nama
    matkul.sks = data.sks
    matkul.deskripsi = data.deskripsi
    db.commit()
    db.refresh(matkul)
    return matkul


# Pengayaan: DELETE /matkul/{kode}, 204 bila berhasil, 404 bila tidak ada
@app.delete("/matkul/{kode}", status_code=204)
def hapus_matkul(kode: str, db: Session = Depends(get_db)):
    matkul = cari_atau_404(db, kode)
    try:
        db.delete(matkul)
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail=f"{kode} masih dipakai di tabel krs")