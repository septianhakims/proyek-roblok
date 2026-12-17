import sqlite3
import pandas as pd

koneksi = sqlite3.connect("roblox.db")

query = """
SELECT brainrot, COUNT(*) AS jumlah_game,
    MAX(pemain) AS pemain_terbanyak,
    SUM(pemain) AS total_pemain,
    100.0 * MAX(pemain) / SUM(pemain) AS persen
FROM daftar_game
WHERE brainrot = 1
"""

print(pd.read_sql(query, koneksi))
koneksi.close()