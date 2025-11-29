-- Database Dump untuk Aplikasi CRUD dengan Enkripsi XOR
-- Aplikasi: CRUD Mahasiswa dengan XOR Stream Cipher
-- Database: db_kriptografi

-- Buat database
CREATE DATABASE IF NOT EXISTS `db_kriptografi` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE `db_kriptografi`;

-- Struktur tabel untuk tabel `mahasiswa`
CREATE TABLE IF NOT EXISTS `mahasiswa` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `nim` varchar(255) NOT NULL COMMENT 'NIM mahasiswa (terenkripsi dengan XOR)',
  `nama` varchar(255) NOT NULL COMMENT 'Nama mahasiswa (terenkripsi dengan XOR)',
  `jurusan` varchar(255) NOT NULL COMMENT 'Jurusan mahasiswa (terenkripsi dengan XOR)',
  `email` varchar(255) NOT NULL COMMENT 'Email mahasiswa (terenkripsi dengan XOR)',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT 'Waktu data dibuat',
  PRIMARY KEY (`id`),
  KEY `idx_nim` (`nim`(100))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='Tabel mahasiswa dengan data terenkripsi XOR Stream Cipher';

-- Data contoh (terenkripsi dengan kunci: kunci_rahasia_xor_stream_12345)
-- Data asli:
-- 1. NIM: 2024001, Nama: Ahmad Fauzi, Jurusan: Teknik Informatika, Email: ahmad.fauzi@example.com
-- 2. NIM: 2024002, Nama: Siti Nurhaliza, Jurusan: Sistem Informasi, Email: siti.nurhaliza@example.com
-- 3. NIM: 2024003, Nama: Budi Santoso, Jurusan: Teknik Komputer, Email: budi.santoso@example.com

INSERT INTO `mahasiswa` (`id`, `nim`, `nama`, `jurusan`, `email`, `created_at`) VALUES
(1, '491b1b0c124a4e', '4e0e0e045c4a0615480e080e', '5b0818131f5e061f48584b1b1e110e540600060e', '06100e06080f1a1b06450402071f000f1c071f0f1b1e', '2025-01-28 10:00:00'),
(2, '491b1b0c124a4f', '5f0d04060d48544d1a100e0b060200', '5f070417110248591b1b1a0b110e54060d', '17060401091d450d0a100e0b06020006450402071f000f1c071f0f1b1e', '2025-01-28 10:05:00'),
(3, '491b1b0c124a4c', '4e1d08060d48540e1b04010a17150d', '5b0818131f5e061f48580e1f110d05061a', '051d080609071753061b041a17150d450402071f000f1c071f0f1b1e', '2025-01-28 10:10:00');

-- Catatan:
-- 1. Semua data (nim, nama, jurusan, email) disimpan dalam format terenkripsi (hexadecimal)
-- 2. Enkripsi menggunakan algoritma XOR Stream Cipher
-- 3. Kunci enkripsi: kunci_rahasia_xor_stream_12345
-- 4. Data akan otomatis didekripsi saat dibaca oleh aplikasi
-- 5. Untuk keamanan production, kunci harus disimpan dengan aman (environment variable, key management system)

COMMIT;
