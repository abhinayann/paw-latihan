"use client";
import { useEffect, useRef, useState } from "react";

const API = "http://localhost:8000";
const MIN = 50;
const MAKS = 4400; // 4000 + 100 * A, dengan A = 4

export default function Ringkas() {
  const [teks, setTeks] = useState("");
  const [memuat, setMemuat] = useState(false);
  const [detik, setDetik] = useState(0);
  const [hasil, setHasil] = useState(null); // { poin: "baris1\nbaris2", kategori: "..." }
  const [galat, setGalat] = useState("");
  const pengendali = useRef(null);

  // Hitung detik berjalan selama memuat, untuk teks status
  useEffect(() => {
    if (!memuat) return;
    setDetik(0);
    const jam = setInterval(() => setDetik((d) => d + 1), 1000);
    return () => clearInterval(jam);
  }, [memuat]);

  async function ringkas() {
    setGalat("");
    setHasil(null);
    setMemuat(true);
    const ac = new AbortController();
    pengendali.current = ac;

    try {
      const res = await fetch(`${API}/ringkas`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ teks }),
        signal: ac.signal,
      });
      const isi = await res.json();

      if (res.ok) {
        setHasil({ poin: isi.poin.join("\n"), kategori: isi.kategori });
      } else if (res.status === 422) {
        setGalat(`Teks harus ${MIN} sampai ${MAKS} karakter.`);
      } else if (res.status === 502) {
        setGalat("Layanan AI sedang gagal memberi ringkasan yang valid (502). Silakan coba lagi beberapa saat lagi.");
      } else {
        setGalat(`Terjadi galat dari server (kode ${res.status}).`);
      }
    } catch (err) {
      if (err.name === "AbortError") {
        setGalat("Permintaan dibatalkan.");
      } else {
        setGalat("Tidak bisa terhubung ke server. Pastikan server FastAPI berjalan, lalu coba lagi.");
      }
    } finally {
      setMemuat(false);
      pengendali.current = null;
    }
  }

  function batal() {
    pengendali.current?.abort();
  }

  const panjang = teks.length;
  const valid = panjang >= MIN && panjang <= MAKS;

  return (
    <main>
      <h1>Ringkas pengumuman</h1>

      <label htmlFor="teks">Tempel teks pengumuman</label>
      <textarea
        id="teks"
        rows={10}
        style={{ width: "100%" }}
        value={teks}
        onChange={(e) => setTeks(e.target.value)}
        placeholder="Tempel pengumuman kampus di sini (minimal 50 karakter)"
      />
      <p>
        {panjang} / {MAKS} karakter {panjang > 0 && panjang < MIN && `(kurang ${MIN - panjang} lagi)`}
      </p>

      <button onClick={ringkas} disabled={memuat || !valid}>
        {memuat ? "Meringkas..." : "Ringkas"}
      </button>{" "}
      {memuat && <button onClick={batal}>Batalkan</button>}

      {memuat && (
        <p role="status">
          Sedang meringkas dengan AI, biasanya 3 sampai 10 detik. Sudah berjalan {detik} detik.
        </p>
      )}

      {galat && (
        <p role="alert" style={{ color: "crimson" }}>
          {galat}
        </p>
      )}

      {hasil && (
        <section style={{ border: "2px solid #6d28d9", borderRadius: 8, padding: 12, marginTop: 16 }}>
          <p>
            <strong style={{ background: "#ede9fe", color: "#5b21b6", padding: "2px 8px", borderRadius: 999 }}>
              Dibuat AI
            </strong>{" "}
            Periksa dan sunting sebelum dipakai, karena AI bisa keliru.
          </p>

          <label htmlFor="poin">Poin ringkasan (satu poin per baris)</label>
          <textarea
            id="poin"
            rows={4}
            style={{ width: "100%" }}
            value={hasil.poin}
            onChange={(e) => setHasil({ ...hasil, poin: e.target.value })}
          />

          <label htmlFor="kategori">Kategori</label>{" "}
          <select
            id="kategori"
            value={hasil.kategori}
            onChange={(e) => setHasil({ ...hasil, kategori: e.target.value })}
          >
            <option value="akademik">akademik</option>
            <option value="beasiswa">beasiswa</option>
            <option value="kegiatan">kegiatan</option>
            <option value="administrasi">administrasi</option>
            <option value="lainnya">lainnya</option>
          </select>
        </section>
      )}
    </main>
  );
}