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

@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}

# TODO 1: GET /matkul dengan query sks (opsional) dan batas (bawaan 5 + A)
# TODO 2: GET /matkul/{kode}, 404 bila tidak ada
# TODO 3: model MatkulIn dan POST /matkul (201, 409 bila kode sudah ada)
# TODO 4: PUT /matkul/{kode} dan DELETE /matkul/{kode} (204)


# Soal 2.1 (TODO 1): daftar mata kuliah, bisa disaring ?sks= dan dibatasi ?batas=
@app.get("/matkul")
def daftar_matkul(sks: int | None = None, batas: int = 9):
    hasil = DATA
    if sks is not None:
        hasil = [m for m in DATA if m["sks"] == sks]
    return hasil[:batas]


# Soal 2.2 (TODO 2): detail satu mata kuliah berdasarkan kode, 404 bila tidak ada
@app.get("/matkul/{kode}")
def detail_matkul(kode: str):
    for m in DATA:
        if m["kode"] == kode:
            return m
    raise HTTPException(status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan")


# Soal 2.4: sapaan dengan path parameter nama
@app.get("/halo/{nama}")
def halo(nama: str):
    return {"pesan": f"Halo, {nama}! Selamat datang di API KRS."}
