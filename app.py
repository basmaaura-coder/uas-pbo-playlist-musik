from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)
DATABASE = "playlist.db"


class Lagu:
    """Class untuk merepresentasikan satu lagu dalam playlist."""

    def __init__(self, judul, penyanyi, genre, tahun, id=None):
        self.id = id
        self.judul = judul
        self.penyanyi = penyanyi
        self.genre = genre
        self.tahun = tahun

    def to_dict(self):
        return {
            "id": self.id,
            "judul": self.judul,
            "penyanyi": self.penyanyi,
            "genre": self.genre,
            "tahun": self.tahun
        }


class Database:
    """Mengatur koneksi database dan pembuatan tabel."""

    @staticmethod
    def get_connection():
        connection = sqlite3.connect(DATABASE)
        connection.row_factory = sqlite3.Row
        return connection

    @staticmethod
    def initialize():
        with Database.get_connection() as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS lagu (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    judul TEXT NOT NULL,
                    penyanyi TEXT NOT NULL,
                    genre TEXT NOT NULL,
                    tahun INTEGER NOT NULL
                )
            """)


class PlaylistService:
    """Menangani proses CRUD untuk playlist musik."""

    @staticmethod
    def validate(data):
        if not isinstance(data, dict):
            raise ValueError("Data harus dikirim dalam format JSON.")

        judul = data.get("judul")
        penyanyi = data.get("penyanyi")
        genre = data.get("genre")
        tahun = data.get("tahun")

        if not isinstance(judul, str) or not judul.strip():
            raise ValueError("Field 'judul' wajib diisi.")
        if not isinstance(penyanyi, str) or not penyanyi.strip():
            raise ValueError("Field 'penyanyi' wajib diisi.")
        if not isinstance(genre, str) or not genre.strip():
            raise ValueError("Field 'genre' wajib diisi.")
        if isinstance(tahun, bool) or not isinstance(tahun, int) or not 1 <= tahun <= 2100:
            raise ValueError("Field 'tahun' harus berupa angka tahun yang valid.")

        return judul.strip(), penyanyi.strip(), genre.strip(), tahun

    @staticmethod
    def get_all():
        with Database.get_connection() as connection:
            rows = connection.execute(
                "SELECT * FROM lagu ORDER BY id"
            ).fetchall()
            return [
                Lagu(row["judul"], row["penyanyi"], row["genre"],
                     row["tahun"], row["id"]).to_dict()
                for row in rows
            ]

    @staticmethod
    def get_by_id(lagu_id):
        with Database.get_connection() as connection:
            row = connection.execute(
                "SELECT * FROM lagu WHERE id = ?", (lagu_id,)
            ).fetchone()

            if row is None:
                return None

            return Lagu(row["judul"], row["penyanyi"], row["genre"],
                        row["tahun"], row["id"]).to_dict()

    @staticmethod
    def create(data):
        judul, penyanyi, genre, tahun = PlaylistService.validate(data)

        with Database.get_connection() as connection:
            cursor = connection.execute(
                """INSERT INTO lagu (judul, penyanyi, genre, tahun)
                   VALUES (?, ?, ?, ?)""",
                (judul, penyanyi, genre, tahun)
            )
            lagu_id = cursor.lastrowid

        return PlaylistService.get_by_id(lagu_id)

    @staticmethod
    def update(lagu_id, data):
        if PlaylistService.get_by_id(lagu_id) is None:
            return None

        judul, penyanyi, genre, tahun = PlaylistService.validate(data)

        with Database.get_connection() as connection:
            connection.execute(
                """UPDATE lagu
                   SET judul = ?, penyanyi = ?, genre = ?, tahun = ?
                   WHERE id = ?""",
                (judul, penyanyi, genre, tahun, lagu_id)
            )

        return PlaylistService.get_by_id(lagu_id)

    @staticmethod
    def delete(lagu_id):
        with Database.get_connection() as connection:
            cursor = connection.execute(
                "DELETE FROM lagu WHERE id = ?", (lagu_id,)
            )
            return cursor.rowcount > 0


@app.get("/")
def home():
    return jsonify({
        "pesan": "REST API Playlist Musik",
        "endpoint": {
            "GET /lagu": "Melihat semua lagu",
            "GET /lagu/<id>": "Melihat detail satu lagu",
            "POST /lagu": "Menambahkan lagu",
            "PUT /lagu/<id>": "Mengubah data lagu",
            "DELETE /lagu/<id>": "Menghapus lagu"
        }
    }), 200


@app.get("/lagu")
def get_lagu():
    return jsonify({
        "pesan": "Daftar lagu berhasil diambil",
        "data": PlaylistService.get_all()
    }), 200


@app.get("/lagu/<int:lagu_id>")
def get_lagu_by_id(lagu_id):
    lagu = PlaylistService.get_by_id(lagu_id)
    if lagu is None:
        return jsonify({"pesan": "Lagu tidak ditemukan"}), 404
    return jsonify({"data": lagu}), 200


@app.post("/lagu")
def create_lagu():
    try:
        lagu = PlaylistService.create(request.get_json(silent=True))
        return jsonify({
            "pesan": "Lagu berhasil ditambahkan ke playlist",
            "data": lagu
        }), 201
    except ValueError as error:
        return jsonify({"pesan": str(error)}), 400


@app.put("/lagu/<int:lagu_id>")
def update_lagu(lagu_id):
    try:
        lagu = PlaylistService.update(
            lagu_id, request.get_json(silent=True)
        )
        if lagu is None:
            return jsonify({"pesan": "Lagu tidak ditemukan"}), 404
        return jsonify({
            "pesan": "Data lagu berhasil diperbarui",
            "data": lagu
        }), 200
    except ValueError as error:
        return jsonify({"pesan": str(error)}), 400


@app.delete("/lagu/<int:lagu_id>")
def delete_lagu(lagu_id):
    if not PlaylistService.delete(lagu_id):
        return jsonify({"pesan": "Lagu tidak ditemukan"}), 404
    return jsonify({"pesan": "Lagu berhasil dihapus dari playlist"}), 200


if __name__ == "__main__":
    Database.initialize()
    app.run(debug=True)
