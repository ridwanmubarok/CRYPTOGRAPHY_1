"""
Aplikasi Web CRUD Mahasiswa dengan Enkripsi XOR Stream Cipher
Author: TUGAS CRYPTOGRAPHY
NAMA : Ridwan Mubarok
NIM  : 230401010053
"""

from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from database import Database
from crud_operations import MahasiswaCRUD

app = Flask(__name__)
app.secret_key = 'your-secret-key-here-change-in-production'

# Initialize CRUD operations
crud = MahasiswaCRUD()

# Initialize database on startup
db = Database()
db.create_database_and_table()


@app.route('/')
def index():
    """Halaman utama - menampilkan semua data mahasiswa"""
    data = crud.read_all()
    return render_template('index.html', mahasiswa_list=data)


@app.route('/add', methods=['POST'])
def add_mahasiswa():
    """Tambah data mahasiswa baru"""
    nim = request.form.get('nim', '').strip()
    nama = request.form.get('nama', '').strip()
    jurusan = request.form.get('jurusan', '').strip()
    email = request.form.get('email', '').strip()

    if nim and nama and jurusan and email:
        crud.create(nim, nama, jurusan, email)
        flash('Data mahasiswa berhasil ditambahkan!', 'success')
    else:
        flash('Semua field harus diisi!', 'error')

    return redirect(url_for('index'))


@app.route('/update/<int:id>', methods=['POST'])
def update_mahasiswa(id):
    """Update data mahasiswa"""
    nim = request.form.get('nim', '').strip()
    nama = request.form.get('nama', '').strip()
    jurusan = request.form.get('jurusan', '').strip()
    email = request.form.get('email', '').strip()

    if nim and nama and jurusan and email:
        crud.update(id, nim, nama, jurusan, email)
        flash('Data mahasiswa berhasil diupdate!', 'success')
    else:
        flash('Semua field harus diisi!', 'error')

    return redirect(url_for('index'))


@app.route('/delete/<int:id>', methods=['POST'])
def delete_mahasiswa(id):
    """Hapus data mahasiswa"""
    crud.delete(id)
    flash('Data mahasiswa berhasil dihapus!', 'success')
    return redirect(url_for('index'))


@app.route('/search', methods=['GET'])
def search_mahasiswa():
    """Cari mahasiswa by NIM"""
    nim = request.args.get('nim', '').strip()

    if nim:
        data = crud.search_by_nim(nim)
        if data:
            return render_template('index.html', mahasiswa_list=[data], search_query=nim)
        else:
            flash(f'Mahasiswa dengan NIM "{nim}" tidak ditemukan!', 'error')

    return redirect(url_for('index'))


@app.route('/get/<int:id>')
def get_mahasiswa(id):
    """Get data mahasiswa by ID (untuk AJAX)"""
    data = crud.read_by_id(id)
    if data:
        return jsonify(data)
    return jsonify({'error': 'Data tidak ditemukan'}), 404


@app.route('/encrypted')
def view_encrypted():
    """Lihat data terenkripsi di database"""
    db = Database()
    encrypted_data = []

    if db.connect():
        query = "SELECT * FROM mahasiswa"
        data = db.fetch_all(query)
        db.disconnect()
        encrypted_data = data if data else []

    return render_template('encrypted.html', encrypted_data=encrypted_data)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
