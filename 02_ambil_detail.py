# Langkah 2: ambil genre, like, dan total dimainin dari Roblox
# Pertama kali jalan lama, sekitar 15 menit. Kalau putus di tengah, jalanin lagi: lanjut dari yang terakhir.

import sys
import time
from datetime import datetime
from pathlib import Path

import pandas as pd
import requests

sys.stdout.reconfigure(encoding="utf-8")
folder = Path(__file__).parent / "data"


def minta(alamat, params=None):
    """Minta data ke Roblox. Kalau disuruh pelan-pelan (429), tunggu terus coba lagi."""
    for percobaan in range(10):
        try:
            jawaban = requests.get(alamat, params=params, timeout=30)
        except requests.RequestException:
            time.sleep(10)
            continue
        if jawaban.status_code == 429 or jawaban.status_code >= 500:
            time.sleep(10)
            continue
        jawaban.raise_for_status()
        return jawaban.json()
    raise RuntimeError("Roblox nggak jawab terus. Coba jalanin lagi nanti.")


# 1. Pilih game: 500 paling rame, plus semua yang ada kata brainrot
daftar = pd.read_csv(folder / "daftar_game.csv")
daftar = daftar.sort_values("pemain", ascending=False)
daftar["top_500"] = 0
daftar.iloc[:500, daftar.columns.get_loc("top_500")] = 1
pilihan = daftar[(daftar["top_500"] == 1) | (daftar["brainrot"] == 1)]
jumlah_pilihan = len(pilihan)
print("Game yang diambil:", jumlah_pilihan)

# 2. Tuker place_id jadi universe_id, satu-satu
file_id = folder / "id_universe.csv"
if not file_id.exists():
    file_id.write_text("place_id,universe_id\n")
sudah = set(pd.read_csv(file_id)["place_id"])

for nomor, place_id in enumerate(pilihan["place_id"], start=1):
    if place_id not in sudah:
        isi = minta(f"https://apis.roblox.com/universes/v1/places/{place_id}/universe")
        with open(file_id, "a") as f:
            f.write(f"{place_id},{isi['universeId'] or ''}\n")
        time.sleep(0.5)
    if nomor % 50 == 0:
        print(f"  {nomor} dari {len(pilihan)}")

pasangan = pd.read_csv(file_id).dropna()
pasangan["universe_id"] = pasangan["universe_id"].astype("int64")
pilihan = pilihan.merge(pasangan, on="place_id")

# 3. Ambil detail dan like, 50 game sekali minta
semua_id = pilihan["universe_id"].tolist()
detail, suara = [], []
for i in range(0, len(semua_id), 50):
    params = {"universeIds": ",".join(str(x) for x in semua_id[i:i + 50])}
    detail += minta("https://games.roblox.com/v1/games", params)["data"]
    suara += minta("https://games.roblox.com/v1/games/votes", params)["data"]

# 4. Pilih kolom yang dipakai, terus kasih nama yang gampang
detail = pd.DataFrame(detail)[["id", "genre_l1", "genre_l2", "visits", "favoritedCount", "maxPlayers", "created"]]
detail.columns = ["universe_id", "genre", "subgenre", "dimainin", "favorit", "maks_pemain", "dibuat"]
detail["dibuat"] = detail["dibuat"].str[:10]
suara = pd.DataFrame(suara)
suara.columns = ["universe_id", "suka", "nggak_suka"]

# 5. Gabungin, terus simpen
hasil = pilihan[["place_id", "universe_id", "top_500"]]
hasil = hasil.merge(detail, on="universe_id").merge(suara, on="universe_id")
hasil["waktu_ambil"] = datetime.now().strftime("%Y-%m-%d %H:%M")
hasil.to_csv(folder / "detail_game.csv", index=False, encoding="utf-8-sig")

# 6. Cek hasilnya
print()
print("Jumlah baris  :", len(hasil))
print("Disembunyiin  :", jumlah_pilihan - len(hasil), "game, Roblox nggak ngasih detailnya")
print("Genre kosong  :", (hasil["genre"].isna() | (hasil["genre"] == "")).sum())
print()
print("Jumlah game per genre (500 teratas):")
print(hasil[hasil["top_500"] == 1]["genre"].value_counts().head(10).to_string())
