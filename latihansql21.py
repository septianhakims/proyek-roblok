import sqlite3
import pandas as pd

koneksi = sqlite3.connect("roblox.db")

query = """
SELECT
    CASE
        WHEN dibuat >= '2026-01-01' THEN 'Baru'
        ELSE 'Lama'
    END AS umur,
    COUNT(*) AS jumlah_game
FROM detail_game
WHERE top_500 = 1
GROUP BY umur
"""

print(pd.read_sql(query, koneksi))
koneksi.close()
