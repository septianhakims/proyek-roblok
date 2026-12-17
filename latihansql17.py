import sqlite3
import pandas as pd

koneksi = sqlite3.connect("roblox.db")

query = """
SELECT SUM(pemain) AS total_pemain, AVG(pemain) AS rata_rata_pemain
FROM daftar_game
"""

print(pd.read_sql(query, koneksi))
koneksi.close()
