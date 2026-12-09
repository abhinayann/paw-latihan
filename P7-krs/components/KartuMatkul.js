import gaya from "./kartu.module.css";

export default function KartuMatkul({ kode, nama, sks }) {
  return (
    <article className={gaya.kartu}>
      <strong>{kode}</strong> — {nama} ({sks} SKS)
    </article>
  );
}