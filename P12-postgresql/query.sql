-- =============================================
-- P12 Bagian 1: Query KRS
-- Najib Abhinaya, 124140124
-- =============================================

-- Soal 1.1: buat pengguna dan basis data (dijalankan sebagai postgres)
-- CREATE USER abin WITH PASSWORD '********';
-- CREATE DATABASE krs_124140124 OWNER abin;
-- Lalu dari folder P12-postgresql:
--   psql -U abin -d krs_124140124 -f schema.sql
--   psql -U abin -d krs_124140124 -f seed.sql


-- Soal 1.2: tambahkan diri ke tabel mahasiswa, lalu ambil tiga mata kuliah semester 3
INSERT INTO mahasiswa (nim, nama) VALUES ('124140124', 'Najib Abhinaya');

INSERT INTO krs (mahasiswa_id, matkul_id, semester)
SELECT mh.id, mk.id, 3
FROM mahasiswa mh, matkul mk
WHERE mh.nim = '124140124'
  AND mk.kode IN ('IF25-22014', 'IF25-21012', 'IF25-21020');

-- Soal 1.3: KRS lengkap semester 3 dengan JOIN tiga tabel
SELECT mh.nama AS mahasiswa, mk.nama AS matkul, mk.sks
FROM krs k
JOIN mahasiswa mh ON mh.id = k.mahasiswa_id
JOIN matkul mk ON mk.id = k.matkul_id
WHERE k.semester = 3
ORDER BY mh.nama, mk.nama;

-- Soal 1.4: total SKS per mahasiswa yang di atas 6
SELECT mh.nama, SUM(mk.sks) AS total_sks
FROM krs k
JOIN mahasiswa mh ON mh.id = k.mahasiswa_id
JOIN matkul mk ON mk.id = k.matkul_id
GROUP BY mh.id, mh.nama
HAVING SUM(mk.sks) > 6
ORDER BY total_sks DESC;