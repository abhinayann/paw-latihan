"use client";
import { useEffect, useState } from "react";
import KartuMatkul from "../components/KartuMatkul";

const API = "http://localhost:8000";
const KOSONG = { kode: "", nama: "", sks: "" };

export default function Beranda() {
  const [matkul, setMatkul] = useState([]);
  const [memuat, setMemuat] = useState(true);
  const [gagal, setGagal] = useState("");
  const [form, setForm] = useState(KOSONG);
  const [galat, setGalat] = useState({});
  const [berhasil, setBerhasil] = useState("");
  const [gagalKirim, setGagalKirim] = useState("");

  // Soal 4.3: ambil data dari API FastAPI
  function muatData() {
    fetch(`${API}/matkul`)
      .then((res) => {
        if (!res.ok) throw new Error(`Status ${res.status}`);
        return res.json();
      })
      .then((data) => setMatkul(data))
      .catch((err) => setGagal(`Gagal memuat data: ${err.message}`))
      .finally(() => setMemuat(false));
  }

  useEffect(() => {
    muatData();
  }, []);

  function ubah(e) {
    setForm({ ...form, [e.target.name]: e.target.value });
  }

  // Soal 4.3: formulir mengirim POST; Soal 4.4: tampilkan pesan 422, 201, dan 409
  async function kirim(e) {
    e.preventDefault();
    setGalat({});
    setBerhasil("");
    setGagalKirim("");
    try {
      const res = await fetch(`${API}/matkul`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ ...form, sks: Number(form.sks) }),
      });
      const isi = await res.json();
      if (res.status === 201) {
        setBerhasil(`Berhasil menambahkan ${isi.kode} - ${isi.nama}`);
        setForm(KOSONG);
        muatData();
      } else if (res.status === 422) {
        const pesan = {};
        for (const d of isi.detail) {
          const kolom = d.loc[d.loc.length - 1];
          pesan[kolom] = d.msg;
        }
        setGalat(pesan);
      } else {
        setGagalKirim(`Gagal (${res.status}): ${isi.detail}`);
      }
    } catch (err) {
      setGagalKirim(`Tidak bisa menghubungi server: ${err.message}`);
    }
  }

  return (
    <main>
      <h1>Mata kuliah</h1>
      {memuat && <p>Memuat...</p>}
      {gagal && <p role="alert">{gagal}</p>}
      {matkul.map((m) => (
        <KartuMatkul key={m.kode} kode={m.kode} nama={m.nama} sks={m.sks} />
      ))}

      <h2>Tambah mata kuliah</h2>
      <form onSubmit={kirim} noValidate>
        <p>
          <label>
            Kode <input name="kode" value={form.kode} onChange={ubah} placeholder="IF25-22099" />
          </label>
          {galat.kode && <span role="alert"> {galat.kode}</span>}
        </p>
        <p>
          <label>
            Nama <input name="nama" value={form.nama} onChange={ubah} placeholder="Pemrograman Web Lanjut" />
          </label>
          {galat.nama && <span role="alert"> {galat.nama}</span>}
        </p>
        <p>
          <label>
            SKS <input name="sks" type="number" value={form.sks} onChange={ubah} placeholder="3" />
          </label>
          {galat.sks && <span role="alert"> {galat.sks}</span>}
        </p>
        <button type="submit">Tambah</button>
      </form>
      {berhasil && <p role="status" style={{ color: "green" }}>{berhasil}</p>}
      {gagalKirim && <p role="alert">{gagalKirim}</p>}
    </main>
  );
}