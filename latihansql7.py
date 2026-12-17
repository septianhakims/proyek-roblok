import sqlite3
import pandas as pd

koneksi = sqlite3.connect("roblox.db")

query = """
SELECT brainrot, 100.0 * SUM([pemain]) / (SELECT SUM(pemain) FROM daftar_game) AS persen
FROM daftar_game
GROUP BY brainrot
"""

print(pd.read_sql(query, koneksi))
koneksi.close()