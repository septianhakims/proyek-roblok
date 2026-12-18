import sqlite3
import pandas as pd

koneksi = sqlite3.connect("roblox.db")

query = """
SELECT nama, pemain
FROM daftar_game
WHERE brainrot = 1
ORDER BY pemain DESC
LIMIT 5
"""

print(pd.read_sql(query, koneksi))
koneksi.close()