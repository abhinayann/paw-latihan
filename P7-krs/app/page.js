"use client";
import { useEffect, useState } from "react";
import KartuMatkul from "../components/KartuMatkul";

const API = "http://localhost:8000";

export default function Beranda() {
  const [matkul, setMatkul] = useState([]);
  const [memuat, setMemuat] = useState(true);
  const [gagal, setGagal] = useState("");

  useEffect(() => {
    fetch(`${API}/matkul`)
      .then((res) => {
        if (!res.ok) throw new Error(`Status ${res.status}`);
        return res.json();
      })
      .then((data) => setMatkul(data))
      .catch((err) => setGagal(`Gagal memuat data: ${err.message}`))
      .finally(() => setMemuat(false));
  }, []);

  return (
    <main>
      <h1>Mata kuliah</h1>
      {memuat && <p>Memuat...</p>}
      {gagal && <p role="alert">{gagal}</p>}
      {matkul.map((m) => (
        <KartuMatkul key={m.kode} kode={m.kode} nama={m.nama} sks={m.sks} />
      ))}
    </main>
  );
}