import sqlite3
import pandas as pd

koneksi = sqlite3.connect("roblox.db")

query = """
SELECT nama, pemain
FROM daftar_game
WHERE pemain > 200000
ORDER BY pemain DESC
"""

print(pd.read_sql(query, koneksi))
koneksi.close()
