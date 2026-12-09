from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base

# Soal 2.1: class Matkul mewakili tabel matkul
class Matkul(Base):
    __tablename__ = "matkul"

    id: Mapped[int] = mapped_column(primary_key=True)
    kode: Mapped[str] = mapped_column(String(12), unique=True)
    nama: Mapped[str] = mapped_column(Text)
    sks: Mapped[int]
    # Soal 3.2: kolom baru, boleh kosong
    deskripsi: Mapped[str | None] = mapped_column(Text)