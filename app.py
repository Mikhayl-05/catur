"""
app.py — Python Bridge Server untuk Grandmaster Singularity RL
=====================================================================
Cara menjalankan:
  1. Install dependency (sekali saja):
       pip install flask flask-cors

  2. Jalankan server:
       python app.py

  3. Buka file HTML di browser seperti biasa.

Server akan menyimpan data AI ke file `ai_brain.json`
di folder yang sama dengan script ini.
=====================================================================
"""

import json
import os
from datetime import datetime
from flask import Flask, request, jsonify
from flask_cors import CORS

# ── Setup ──────────────────────────────────────────────────────────
app = Flask(__name__)
CORS(app)  # Izinkan request dari file HTML lokal (CORS)

BRAIN_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ai_brain.json")

# ── Helpers ────────────────────────────────────────────────────────
def load_brain():
    """Baca ai_brain.json. Kembalikan dict kosong jika belum ada."""
    if os.path.exists(BRAIN_FILE):
        try:
            with open(BRAIN_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError) as e:
            print(f"[WARN] Gagal membaca {BRAIN_FILE}: {e}")
    return {}

def save_brain(data: dict):
    """Tulis data ke ai_brain.json dengan pretty-print."""
    data["saved_at"] = datetime.now().isoformat()
    with open(BRAIN_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    size_kb = os.path.getsize(BRAIN_FILE) / 1024
    print(f"[SAVE] ai_brain.json diperbarui — {size_kb:.1f} KB  |  "
          f"Q-Pairs: {len(data.get('qTable', {}))}  |  "
          f"Games: {data.get('rlGamesLearned', 0)}")

# ── Routes ─────────────────────────────────────────────────────────

@app.route("/ping")
def ping():
    """Digunakan HTML untuk mengecek apakah server aktif."""
    return jsonify({"status": "ok", "message": "Python Bridge aktif!"}), 200


@app.route("/data", methods=["GET"])
def get_data():
    """Kirim data ai_brain.json ke browser saat halaman dimuat."""
    brain = load_brain()
    if not brain:
        return jsonify({"error": "Belum ada data tersimpan"}), 404
    return jsonify(brain), 200


@app.route("/data", methods=["POST"])
def post_data():
    """Terima data JSON dari browser dan simpan ke ai_brain.json."""
    try:
        data = request.get_json(force=True)
        if not data:
            return jsonify({"error": "Body JSON kosong"}), 400

        save_brain(data)
        return jsonify({
            "status": "ok",
            "message": "Data berhasil disimpan ke ai_brain.json",
            "q_pairs": len(data.get("qTable", {})),
            "games_learned": data.get("rlGamesLearned", 0),
            "saved_at": data.get("saved_at")
        }), 200

    except Exception as e:
        print(f"[ERROR] {e}")
        return jsonify({"error": str(e)}), 500


@app.route("/stats")
def stats():
    """Endpoint opsional: lihat ringkasan stats di browser/terminal."""
    brain = load_brain()
    if not brain:
        return jsonify({"error": "Belum ada data"}), 404

    summary = {
        "q_table_size": len(brain.get("qTable", {})),
        "games_learned": brain.get("rlGamesLearned", 0),
        "epsilon": brain.get("rlEpsilon", 1.0),
        "bait_count": brain.get("rlBaitCount", 0),
        "scores": brain.get("scores", {}),
        "version": brain.get("version", "unknown"),
        "timestamp": brain.get("timestamp", "unknown"),
        "saved_at": brain.get("saved_at", "unknown"),
        "file_size_kb": round(os.path.getsize(BRAIN_FILE) / 1024, 2) if os.path.exists(BRAIN_FILE) else 0
    }
    return jsonify(summary), 200


@app.route("/reset", methods=["DELETE"])
def reset_brain():
    """Endpoint opsional: hapus ai_brain.json dari terminal/curl."""
    if os.path.exists(BRAIN_FILE):
        os.remove(BRAIN_FILE)
        print("[RESET] ai_brain.json dihapus.")
        return jsonify({"status": "ok", "message": "Brain direset."}), 200
    return jsonify({"error": "File tidak ditemukan"}), 404


# ── Main ───────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 60)
    print("  🧠  Grandmaster Singularity RL — Python Bridge")
    print("=" * 60)
    print(f"  📂  Brain file : {BRAIN_FILE}")
    print(f"  🌐  Server URL : http://localhost:5000")
    print(f"  📡  Endpoints  :")
    print(f"        GET  /ping   → cek status server")
    print(f"        GET  /data   → baca ai_brain.json")
    print(f"        POST /data   → simpan ai_brain.json")
    print(f"        GET  /stats  → ringkasan statistik")
    print(f"        DEL  /reset  → hapus ai_brain.json")
    print("=" * 60)
    print("  Tekan Ctrl+C untuk menghentikan server.")
    print("=" * 60)

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False  # Ganti True untuk mode development
    )
