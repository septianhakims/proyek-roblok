import sqlite3
import pandas as pd

koneksi = sqlite3.connect("roblox.db")

query = """
SELECT COUNT(*) AS jumlah_game
FROM daftar_game
WHERE pemain = 0
"""

print(pd.read_sql(query, koneksi))
koneksi.close()
