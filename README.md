# Aplikasi CRUD Mahasiswa dengan Enkripsi XOR Stream Cipher

Aplikasi web berbasis Flask untuk melakukan operasi CRUD (Create, Read, Update, Delete) pada database MySQL dengan enkripsi data menggunakan **XOR Stream Cipher**.

## Fitur Utama

- **CREATE**: Menambah data mahasiswa baru dengan enkripsi otomatis
- **READ**: Menampilkan data mahasiswa yang sudah didekripsi
- **UPDATE**: Mengubah data mahasiswa dengan enkripsi otomatis
- **DELETE**: Menghapus data mahasiswa
- **SEARCH**: Mencari mahasiswa berdasarkan NIM
- **Enkripsi XOR Stream Cipher**: Semua data sensitif (NIM, Nama, Jurusan, Email) dienkripsi sebelum disimpan ke database
- **Web UI**: Interface web yang simple, compact, dan responsive

## Teknologi yang Digunakan

- **Python 3.x**: Bahasa pemrograman utama
- **Flask**: Web framework untuk UI
- **MySQL**: Database untuk menyimpan data terenkripsi
- **mysql-connector-python**: Library untuk koneksi ke MySQL
- **XOR Stream Cipher**: Algoritma kriptografi simetris sederhana

## Struktur Project

```
tugas_cry/
│
├── config.py                  # Konfigurasi database dan kunci enkripsi
├── xor_cipher.py              # Modul enkripsi/dekripsi XOR
├── database.py                # Modul koneksi dan operasi database
├── crud_operations.py         # Modul operasi CRUD dengan enkripsi
├── app.py                     # Aplikasi Flask (Web Interface)
├── requirements.txt           # Dependencies Python
├── db_kriptografi.sql         # Database dump dengan data contoh
├── templates/                 # Template HTML
│   ├── index.html             # Halaman utama
│   └── encrypted.html         # Halaman data terenkripsi
├── static/                    # File static
│   └── css/
│       └── style.css          # Stylesheet
└── README.md                  # Dokumentasi (file ini)
```

## Cara Instalasi

### 1. Prasyarat

- Python 3.7 atau lebih tinggi
- MySQL Server 5.7 atau lebih tinggi
- pip (Python package manager)

### 2. Clone atau Download Project

```bash
cd tugas_cry
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Atau install manual:
```bash
pip install mysql-connector-python Flask
```

### 4. Setup Database MySQL

#### Opsi A: Import Database Dump (Recommended)

```bash
mysql -u root -p < db_kriptografi.sql
```

Masukkan password MySQL Anda saat diminta.

#### Opsi B: Biarkan Aplikasi Membuat Database Otomatis

Aplikasi akan otomatis membuat database dan tabel saat pertama kali dijalankan.

### 5. Konfigurasi Database

Edit file `config.py` sesuai dengan konfigurasi MySQL Anda:

```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'password_mysql_anda',  # Ubah sesuai password MySQL
    'database': 'db_kriptografi'
}
```

### 6. Jalankan Aplikasi Web

```bash
python app.py
```

Aplikasi akan berjalan di: **http://localhost:5000**

## Cara Penggunaan

### Tampilan Web

Setelah menjalankan `python app.py`, buka browser dan akses `http://localhost:5000`

#### Fitur Web Interface:

1. **Dashboard Utama**
   - Tabel data mahasiswa yang responsive
   - Tombol tambah data mahasiswa
   - Search bar untuk cari by NIM
   - Tombol edit dan hapus pada setiap baris data

2. **Tambah Data Mahasiswa**
   - Klik tombol "➕ Tambah Mahasiswa"
   - Isi form yang muncul (NIM, Nama, Jurusan, Email)
   - Klik "💾 Simpan"

3. **Edit Data Mahasiswa**
   - Klik tombol "✏️" pada data yang ingin diedit
   - Form akan muncul dengan data yang sudah terisi
   - Ubah data yang diperlukan
   - Klik "💾 Update"

4. **Hapus Data Mahasiswa**
   - Klik tombol "🗑️" pada data yang ingin dihapus
   - Konfirmasi penghapusan
   - Data akan terhapus

5. **Cari Mahasiswa**
   - Masukkan NIM di search bar
   - Klik "🔍 Cari"
   - Data yang cocok akan ditampilkan

6. **Lihat Data Terenkripsi**
   - Klik tombol "🔒 Lihat Data Terenkripsi"
   - Akan menampilkan data mentah dari database (terenkripsi)

## Penjelasan Kriptografi XOR Stream Cipher

### Cara Kerja XOR Stream Cipher

1. **Enkripsi**:
   ```
   Ciphertext = Plaintext XOR Key
   ```

2. **Dekripsi**:
   ```
   Plaintext = Ciphertext XOR Key
   ```

3. **Karakteristik**:
   - Menggunakan operasi XOR bitwise
   - Kunci diulang jika lebih pendek dari plaintext
   - Simetris: kunci enkripsi = kunci dekripsi
   - Cepat dan efisien untuk data kecil-menengah

### Contoh Enkripsi

```python
Plaintext: "Ahmad Fauzi"
Key: "kunci_rahasia_xor_stream_12345"

# Proses:
# A (65) XOR k (107) = 42
# h (104) XOR u (117) = 21
# ... dst

Result (Hex): "4e0e0e045c4a0615480e080e"
```

### Keamanan

- **Kekuatan**: Sederhana dan cepat
- **Kelemahan**: Tidak cocok untuk data sangat sensitif (gunakan AES untuk production)
- **Best Practice**: Kunci harus:
  - Panjang dan random
  - Disimpan dengan aman (environment variable)
  - Tidak di-hardcode di production

## File-file Penting

### 1. `config.py`
Berisi konfigurasi database dan kunci enkripsi.

### 2. `xor_cipher.py`
Implementasi algoritma XOR Stream Cipher dengan fungsi:
- `xor_encrypt(plaintext, key)`: Enkripsi data
- `xor_decrypt(ciphertext, key)`: Dekripsi data

### 3. `database.py`
Modul untuk koneksi dan operasi database MySQL.

### 4. `crud_operations.py`
Implementasi operasi CRUD dengan enkripsi/dekripsi otomatis:
- `create()`: Tambah data (auto-encrypt)
- `read_all()`: Baca semua data (auto-decrypt)
- `read_by_id()`: Baca satu data (auto-decrypt)
- `update()`: Update data (auto-encrypt)
- `delete()`: Hapus data
- `search_by_nim()`: Cari by NIM

### 5. `app.py`
Aplikasi web Flask dengan routes untuk:
- `/` - Halaman utama (dashboard)
- `/add` - Tambah data mahasiswa
- `/update/<id>` - Update data mahasiswa
- `/delete/<id>` - Hapus data mahasiswa
- `/search` - Cari mahasiswa by NIM
- `/encrypted` - Lihat data terenkripsi

### 6. `templates/`
Template HTML untuk UI web dengan desain modern dan responsive.

### 7. `static/css/style.css`
Stylesheet dengan:
- Design modern gradient purple
- Responsive layout
- Animasi smooth
- Watermark di footer

### 8. `db_kriptografi.sql`
Database dump berisi:
- Struktur tabel `mahasiswa`
- Data contoh terenkripsi
- Dokumentasi

## Database Schema

```sql
CREATE TABLE mahasiswa (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nim VARCHAR(255) NOT NULL,          -- Terenkripsi
    nama VARCHAR(255) NOT NULL,         -- Terenkripsi
    jurusan VARCHAR(255) NOT NULL,      -- Terenkripsi
    email VARCHAR(255) NOT NULL,        -- Terenkripsi
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_nim (nim(100))
);
```

## Troubleshooting

### Error: "Access denied for user 'root'@'localhost'"

Solusi: Periksa username dan password di `config.py`

### Error: "ModuleNotFoundError: No module named 'mysql'"

Solusi: Install dependencies
```bash
pip install -r requirements.txt
```

### Error: "Can't connect to MySQL server"

Solusi:
- Pastikan MySQL server sudah running
- Periksa host dan port di `config.py`

### Database tidak terbuat otomatis

Solusi: Import manual database dump
```bash
mysql -u root -p < db_kriptografi.sql
```

### Port 5000 sudah digunakan

Solusi: Ubah port di `app.py` (baris terakhir):
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Ganti ke port lain
```

## Catatan Keamanan

1. **Kunci Enkripsi**: Jangan hardcode kunci di production. Gunakan environment variable atau key management system.

2. **XOR Stream Cipher**: Algoritma ini cocok untuk pembelajaran. Untuk aplikasi production, gunakan algoritma yang lebih kuat seperti AES-256.

3. **Database Password**: Jangan commit file `config.py` dengan password asli ke repository public.

4. **SQL Injection**: Aplikasi ini sudah menggunakan parameterized queries untuk mencegah SQL injection.

5. **Secret Key Flask**: Ubah `app.secret_key` di `app.py` dengan kunci yang lebih aman untuk production.

## Fitur UI

- ✅ Design simple, compact & modern
- ✅ Gradient purple yang elegan
- ✅ Modal popup untuk form (tidak perlu refresh page)
- ✅ Responsive untuk mobile & desktop
- ✅ **Watermark "TUGAS CRYPTOGRAPHY - RIDWAN MUBAROK" di footer**
- ✅ Search bar untuk cari mahasiswa
- ✅ Tombol aksi dengan icon emoji
- ✅ Flash messages untuk notifikasi
- ✅ Animasi smooth pada modal & alert

## Pengembangan Lebih Lanjut

- [ ] Tambah autentikasi user
- [ ] Implementasi algoritma enkripsi lebih kuat (AES)
- [ ] Export data ke CSV/PDF
- [ ] Logging aktivitas user
- [ ] Unit testing
- [ ] Pagination untuk data banyak

## Lisensi

Project ini dibuat untuk tujuan pembelajaran kriptografi dan pengembangan aplikasi database.

## Author

**TUGAS CRYPTOGRAPHY**
NAMA : Ridwan Mubarok
NIM  : 230401010053

---

**Selamat mencoba!**
