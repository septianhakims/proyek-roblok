import sqlite3
import pandas as pd

koneksi = sqlite3.connect("roblox.db")

query = """
SELECT 100.0 * MAX(pemain) / SUM(pemain) AS persen
FROM daftar_game
WHERE brainrot = 0
"""

print(pd.read_sql(query, koneksi))
koneksi.close()
