import sqlite3
import pandas as pd

koneksi = sqlite3.connect("roblox.db")

query = """
SELECT brainrot, SUM(pemain) AS jumlah_pemain
FROM daftar_game
GROUP BY brainrot
"""

print(pd.read_sql(query, koneksi))
koneksi.close()