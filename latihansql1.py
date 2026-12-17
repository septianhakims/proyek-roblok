import sqlite3
import pandas as pd

df = pd.read_csv("data/daftar_game.csv")

koneksi = sqlite3.connect("roblox.db")
df.to_sql("daftar_game", koneksi, if_exists="replace", index=False)

query = """
SELECT brainrot, COUNT(*) AS jumlah_game,
    AVG(pemain) AS rata_rata_pemain,
    MAX(pemain) AS pemain_terbanyak
FROM daftar_game
GROUP BY brainrot"""

print(pd.read_sql(query, koneksi))
koneksi.close()