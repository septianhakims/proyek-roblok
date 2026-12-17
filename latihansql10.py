import sqlite3
import pandas as pd

koneksi = sqlite3.connect("roblox.db")

query = """
SELECT
    CASE
        WHEN pemain = 0 THEN 'Kosong'
        WHEN pemain < 1000 THEN 'Biasa'
        ELSE 'Ramai'
    END AS kategori,
    COUNT(*) AS jumlah_game
FROM daftar_game
WHERE brainrot = 1
GROUP BY kategori
"""

print(pd.read_sql(query, koneksi))
koneksi.close()