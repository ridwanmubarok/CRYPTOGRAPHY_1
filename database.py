"""
Modul untuk koneksi dan operasi database MySQL
"""

import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG


class Database:
    def __init__(self):
        """Inisialisasi koneksi database"""
        self.connection = None
        self.cursor = None

    def connect(self):
        """Membuat koneksi ke database MySQL"""
        try:
            self.connection = mysql.connector.connect(**DB_CONFIG)
            if self.connection.is_connected():
                self.cursor = self.connection.cursor(dictionary=True)
                return True
        except Error as e:
            print(f"Error koneksi database: {e}")
            return False

    def disconnect(self):
        """Menutup koneksi database"""
        if self.connection and self.connection.is_connected():
            if self.cursor:
                self.cursor.close()
            self.connection.close()

    def execute_query(self, query, params=None):
        """
        Eksekusi query (INSERT, UPDATE, DELETE)

        Args:
            query (str): Query SQL
            params (tuple): Parameter query

        Returns:
            bool: True jika berhasil, False jika gagal
        """
        try:
            self.cursor.execute(query, params or ())
            self.connection.commit()
            return True
        except Error as e:
            print(f"Error eksekusi query: {e}")
            self.connection.rollback()
            return False

    def fetch_all(self, query, params=None):
        """
        Mengambil semua data dari query SELECT

        Args:
            query (str): Query SQL SELECT
            params (tuple): Parameter query

        Returns:
            list: List of dictionary hasil query
        """
        try:
            self.cursor.execute(query, params or ())
            return self.cursor.fetchall()
        except Error as e:
            print(f"Error fetch data: {e}")
            return []

    def fetch_one(self, query, params=None):
        """
        Mengambil satu data dari query SELECT

        Args:
            query (str): Query SQL SELECT
            params (tuple): Parameter query

        Returns:
            dict: Dictionary hasil query atau None
        """
        try:
            self.cursor.execute(query, params or ())
            return self.cursor.fetchone()
        except Error as e:
            print(f"Error fetch data: {e}")
            return None

    def create_database_and_table(self):
        """Membuat database dan tabel jika belum ada"""
        try:
            # Koneksi tanpa database
            temp_config = DB_CONFIG.copy()
            temp_db = temp_config.pop('database')
            temp_conn = mysql.connector.connect(**temp_config)
            temp_cursor = temp_conn.cursor()

            # Buat database
            temp_cursor.execute(f"CREATE DATABASE IF NOT EXISTS {temp_db}")
            print(f"Database '{temp_db}' berhasil dibuat atau sudah ada.")

            temp_cursor.close()
            temp_conn.close()

            # Koneksi ke database yang baru dibuat
            if self.connect():
                # Buat tabel mahasiswa
                create_table_query = """
                CREATE TABLE IF NOT EXISTS mahasiswa (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nim VARCHAR(255) NOT NULL,
                    nama VARCHAR(255) NOT NULL,
                    jurusan VARCHAR(255) NOT NULL,
                    email VARCHAR(255) NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    INDEX idx_nim (nim(100))
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
                """
                self.cursor.execute(create_table_query)
                self.connection.commit()
                print("Tabel 'mahasiswa' berhasil dibuat atau sudah ada.")
                return True

        except Error as e:
            print(f"Error membuat database/tabel: {e}")
            return False
