import sqlite3
import pandas as pd

koneksi = sqlite3.connect("roblox.db")

detail = pd.read_csv("data/detail_game.csv")
detail.to_sql("detail_game", koneksi, if_exists="replace", index=False)

query = """
SELECT e.genre, COUNT(*) AS jumlah_game, SUM(d.pemain) AS total_pemain
FROM daftar_game d
JOIN detail_game e ON d.place_id = e.place_id
WHERE e.top_500 = 1
GROUP BY e.genre
ORDER BY total_pemain DESC
LIMIT 5
"""

print(pd.read_sql(query, koneksi))
koneksi.close()