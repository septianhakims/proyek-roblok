import sqlite3
import pandas as pd

koneksi = sqlite3.connect("roblox.db")

query = """
SELECT 100.0 * COUNT(*)
    / (SELECT COUNT(*) FROM daftar_game WHERE brainrot = 1) AS persen
FROM daftar_game
WHERE brainrot = 1 AND pemain = 0
"""

print(pd.read_sql(query, koneksi))
koneksi.close()
