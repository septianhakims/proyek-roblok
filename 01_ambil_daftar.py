# Langkah 1: ambil daftar game Roblox dari Rolimons, terus simpen jadi CSV

import sys
from datetime import datetime
from pathlib import Path

import pandas as pd
import requests

sys.stdout.reconfigure(encoding="utf-8")  # biar emoji di nama game nggak bikin error

# 1. Siapin folder data
folder = Path(__file__).parent / "data"
folder.mkdir(exist_ok=True)

# 2. Minta datanya ke internet
alamat = "https://api.rolimons.com/games/v1/gamelist"
jawaban = requests.get(alamat, timeout=60)
jawaban.raise_for_status()
games = jawaban.json()["games"]

# 3. Rapihin: satu game jadi satu baris
baris = []
for place_id, isi in games.items():
    baris.append({
        "place_id": int(place_id),
        "nama": isi[0],
        "pemain": isi[1],
    })
df = pd.DataFrame(baris)

# 4. Tambah dua kolom
df["brainrot"] = df["nama"].str.contains("brainrot", case=False).astype(int)
df["waktu_ambil"] = datetime.now().strftime("%Y-%m-%d %H:%M")

# 5. Urutin dari yang paling rame, terus simpen
df = df.sort_values("pemain", ascending=False)
df.to_csv(folder / "daftar_game.csv", index=False, encoding="utf-8-sig")

# 6. Cek hasilnya
print("Jumlah game       :", len(df))
print("Game brainrot     :", df["brainrot"].sum())
print("Total pemain      :", df["pemain"].sum())
print()
print(df[["nama", "pemain"]].head(10).to_string(index=False))
