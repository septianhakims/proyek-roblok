import sqlite3
import pandas as pd

koneksi = sqlite3.connect("roblox.db")

query = """
SELECT brainrot, COUNT(*) AS jumlah_game
FROM daftar_game
WHERE pemain = 0
GROUP BY brainrot
"""

print(pd.read_sql(query, koneksi))
koneksi.close()