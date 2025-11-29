"""
Modul CRUD Operations dengan Enkripsi XOR
Semua data sensitif (nim, nama, jurusan, email) akan dienkripsi sebelum disimpan
"""

from database import Database
from xor_cipher import xor_encrypt, xor_decrypt
from config import XOR_KEY


class MahasiswaCRUD:
    def __init__(self):
        """Inisialisasi CRUD operations"""
        self.db = Database()

    def create(self, nim, nama, jurusan, email):
        """
        Menambah data mahasiswa baru (CREATE)
        Data akan dienkripsi sebelum disimpan

        Args:
            nim (str): NIM mahasiswa
            nama (str): Nama mahasiswa
            jurusan (str): Jurusan mahasiswa
            email (str): Email mahasiswa

        Returns:
            bool: True jika berhasil, False jika gagal
        """
        if not self.db.connect():
            return False

        # Enkripsi semua data
        nim_encrypted = xor_encrypt(nim, XOR_KEY)
        nama_encrypted = xor_encrypt(nama, XOR_KEY)
        jurusan_encrypted = xor_encrypt(jurusan, XOR_KEY)
        email_encrypted = xor_encrypt(email, XOR_KEY)

        query = """
        INSERT INTO mahasiswa (nim, nama, jurusan, email)
        VALUES (%s, %s, %s, %s)
        """
        params = (nim_encrypted, nama_encrypted, jurusan_encrypted, email_encrypted)

        result = self.db.execute_query(query, params)
        self.db.disconnect()

        if result:
            print("Data mahasiswa berhasil ditambahkan!")
        else:
            print("Gagal menambahkan data mahasiswa.")

        return result

    def read_all(self):
        """
        Mengambil semua data mahasiswa (READ ALL)
        Data akan didekripsi setelah diambil dari database

        Returns:
            list: List data mahasiswa yang sudah didekripsi
        """
        if not self.db.connect():
            return []

        query = "SELECT * FROM mahasiswa ORDER BY id"
        encrypted_data = self.db.fetch_all(query)
        self.db.disconnect()

        # Dekripsi semua data
        decrypted_data = []
        for row in encrypted_data:
            decrypted_row = {
                'id': row['id'],
                'nim': xor_decrypt(row['nim'], XOR_KEY),
                'nama': xor_decrypt(row['nama'], XOR_KEY),
                'jurusan': xor_decrypt(row['jurusan'], XOR_KEY),
                'email': xor_decrypt(row['email'], XOR_KEY),
                'created_at': row['created_at']
            }
            decrypted_data.append(decrypted_row)

        return decrypted_data

    def read_by_id(self, id):
        """
        Mengambil data mahasiswa berdasarkan ID (READ ONE)
        Data akan didekripsi setelah diambil dari database

        Args:
            id (int): ID mahasiswa

        Returns:
            dict: Data mahasiswa yang sudah didekripsi atau None
        """
        if not self.db.connect():
            return None

        query = "SELECT * FROM mahasiswa WHERE id = %s"
        encrypted_data = self.db.fetch_one(query, (id,))
        self.db.disconnect()

        if not encrypted_data:
            return None

        # Dekripsi data
        decrypted_data = {
            'id': encrypted_data['id'],
            'nim': xor_decrypt(encrypted_data['nim'], XOR_KEY),
            'nama': xor_decrypt(encrypted_data['nama'], XOR_KEY),
            'jurusan': xor_decrypt(encrypted_data['jurusan'], XOR_KEY),
            'email': xor_decrypt(encrypted_data['email'], XOR_KEY),
            'created_at': encrypted_data['created_at']
        }

        return decrypted_data

    def update(self, id, nim, nama, jurusan, email):
        """
        Mengupdate data mahasiswa (UPDATE)
        Data akan dienkripsi sebelum disimpan

        Args:
            id (int): ID mahasiswa
            nim (str): NIM mahasiswa baru
            nama (str): Nama mahasiswa baru
            jurusan (str): Jurusan mahasiswa baru
            email (str): Email mahasiswa baru

        Returns:
            bool: True jika berhasil, False jika gagal
        """
        if not self.db.connect():
            return False

        # Enkripsi semua data
        nim_encrypted = xor_encrypt(nim, XOR_KEY)
        nama_encrypted = xor_encrypt(nama, XOR_KEY)
        jurusan_encrypted = xor_encrypt(jurusan, XOR_KEY)
        email_encrypted = xor_encrypt(email, XOR_KEY)

        query = """
        UPDATE mahasiswa
        SET nim = %s, nama = %s, jurusan = %s, email = %s
        WHERE id = %s
        """
        params = (nim_encrypted, nama_encrypted, jurusan_encrypted, email_encrypted, id)

        result = self.db.execute_query(query, params)
        self.db.disconnect()

        if result:
            print("Data mahasiswa berhasil diupdate!")
        else:
            print("Gagal mengupdate data mahasiswa.")

        return result

    def delete(self, id):
        """
        Menghapus data mahasiswa (DELETE)

        Args:
            id (int): ID mahasiswa

        Returns:
            bool: True jika berhasil, False jika gagal
        """
        if not self.db.connect():
            return False

        query = "DELETE FROM mahasiswa WHERE id = %s"
        result = self.db.execute_query(query, (id,))
        self.db.disconnect()

        if result:
            print("Data mahasiswa berhasil dihapus!")
        else:
            print("Gagal menghapus data mahasiswa.")

        return result

    def search_by_nim(self, nim):
        """
        Mencari data mahasiswa berdasarkan NIM
        Karena data terenkripsi, pencarian dilakukan dengan membandingkan
        NIM terenkripsi di database

        Args:
            nim (str): NIM yang dicari

        Returns:
            dict: Data mahasiswa yang ditemukan atau None
        """
        if not self.db.connect():
            return None

        # Enkripsi NIM untuk pencarian
        nim_encrypted = xor_encrypt(nim, XOR_KEY)

        query = "SELECT * FROM mahasiswa WHERE nim = %s"
        encrypted_data = self.db.fetch_one(query, (nim_encrypted,))
        self.db.disconnect()

        if not encrypted_data:
            return None

        # Dekripsi data
        decrypted_data = {
            'id': encrypted_data['id'],
            'nim': xor_decrypt(encrypted_data['nim'], XOR_KEY),
            'nama': xor_decrypt(encrypted_data['nama'], XOR_KEY),
            'jurusan': xor_decrypt(encrypted_data['jurusan'], XOR_KEY),
            'email': xor_decrypt(encrypted_data['email'], XOR_KEY),
            'created_at': encrypted_data['created_at']
        }

        return decrypted_data
