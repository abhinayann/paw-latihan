from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="API KRS")

# Soal 1.3: izinkan halaman Next.js (port 3000) mengambil data dari API ini
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA: list[dict] = [
    {"kode": "IF25-22014", "nama": "Pengembangan Aplikasi Web", "sks": 3},
    {"kode": "IF25-22017", "nama": "Pengembangan Aplikasi Mobile", "sks": 3},
    {"kode": "IF25-21012", "nama": "Basis Data", "sks": 3},
    {"kode": "IF25-21099", "nama": "Kerja Praktik", "sks": 2},
]


# Soal 3.1: model input (dengan aturan validasi) dan model output
class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$", examples=["IF25-22099"])
    nama: str = Field(min_length=3, examples=["Pemrograman Berorientasi Objek"])
    sks: int = Field(ge=1, le=6, examples=[3])


class MatkulOut(BaseModel):
    kode: str
    nama: str
    sks: int


@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}


# Soal 2.1: daftar mata kuliah, bisa disaring ?sks= dan dibatasi ?batas= (bawaan 5 + A = 9)
@app.get("/matkul", response_model=list[MatkulOut])
def daftar_matkul(sks: int | None = None, batas: int = 9):
    hasil = DATA
    if sks is not None:
        hasil = [m for m in DATA if m["sks"] == sks]
    return hasil[:batas]


# Soal 2.2: detail satu mata kuliah, 404 bila tidak ada
@app.get("/matkul/{kode}", response_model=MatkulOut)
def detail_matkul(kode: str):
    for m in DATA:
        if m["kode"] == kode:
            return m
    raise HTTPException(status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan")


# Soal 2.4: sapaan
@app.get("/halo/{nama}")
def halo(nama: str):
    return {"pesan": f"Halo, {nama}! Selamat datang di API KRS."}


# Soal 3.2: tambah mata kuliah, 201 bila berhasil, 409 bila kode sudah ada
@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah_matkul(matkul: MatkulIn):
    for m in DATA:
        if m["kode"] == matkul.kode:
            raise HTTPException(status_code=409, detail=f"Kode {matkul.kode} sudah ada")
    baru = matkul.model_dump()
    DATA.append(baru)
    return baru


# Soal 3.4: ubah mata kuliah, 404 bila kode tidak ada
@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, matkul: MatkulIn):
    for i, m in enumerate(DATA):
        if m["kode"] == kode:
            DATA[i] = {**matkul.model_dump(), "kode": kode}
            return DATA[i]
    raise HTTPException(status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan")


# Soal 4.1: hapus mata kuliah, 204 tanpa isi bila berhasil, 404 bila tidak ada
@app.delete("/matkul/{kode}", status_code=204)
def hapus_matkul(kode: str):
    for i, m in enumerate(DATA):
        if m["kode"] == kode:
            DATA.pop(i)
            return
    raise HTTPException(status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan")