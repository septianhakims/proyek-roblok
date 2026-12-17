import sqlite3
import pandas as pd

koneksi = sqlite3.connect("roblox.db")

query = """
SELECT d.nama, e.genre, d.pemain
FROM daftar_game d
JOIN detail_game e ON d.place_id = e.place_id
ORDER BY d.pemain DESC
LIMIT 5
"""

print(pd.read_sql(query, koneksi))
koneksi.close()
